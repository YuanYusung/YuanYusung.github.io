#!/Users/yusong/miniforge3/bin/python
"""Check a production build without JavaScript, network access or a server."""
from argparse import ArgumentParser
from collections import Counter
import json
from pathlib import Path
from struct import unpack
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup
from pybtex.database import parse_file
import yaml


def target(root, path):
    file = root / path.lstrip("/")
    if file.is_dir():
        return file / "index.html"
    if not file.suffix:
        return file.with_suffix(".html")
    return file


def verify_site(root, schema):
    index = json.loads((root / "research.json").read_text())
    host = index["person"]["url"]
    assert not (root / "zh").exists()
    assert not (root / "assets/js/language.js").exists()
    assert '_zh"' not in json.dumps(index)
    site_map = ET.parse(root / "sitemap.xml")
    urls = [node.text for node in site_map.findall(".//{*}loc")]
    robots = RobotFileParser()
    robots.parse((root / "robots.txt").read_text().splitlines())
    assert urljoin(host, "sitemap.xml") in robots.site_maps()
    assert len(urls) == len(set(urls))
    pages = {}
    for url in urls:
        file = target(root, urlsplit(url).path)
        assert file.exists(), file
        if not file.name.endswith(".html") or file.name.startswith("google"):
            continue
        page = BeautifulSoup(file.read_text(), "html.parser")
        pages[url] = page
        assert page.html["lang"] == "en"
        assert not page.select("#language-toggle, [hreflang^=zh], [href*='/zh/']")
        native_names = page.select("[lang^=zh]")
        assert len(native_names) == 2 and all(
            "native-name" in node["class"] and node.get_text(strip=True) == "袁宇嵩"
            for node in native_names
        ), url
        assert page.select_one(".masthead .native-name") and page.select_one(".sidebar .native-name")
        assert not page.select(".source-note")
        assert "Manuscript sections" not in page.get_text()
        for font in page.select('link[as="font"]'):
            assert target(root, urlsplit(font["href"]).path).read_bytes()[:4] == b"wOF2"
        assert page.select_one('link[rel="canonical"]')["href"] == url, url
        assert len(page.select("main h1")) == 1 and page.select_one("main h1").get_text(strip=True), url
        styles = {urlsplit(tag["href"]).path for tag in page.select('link[rel="stylesheet"]')}
        assert {"/assets/css/main.css", "/assets/css/academic.css"} <= styles, url
        assert page.select_one(".masthead #site-nav"), url
        contact = page.select_one('.sidebar a[href^="mailto:"]')
        assert contact and contact["href"] == "mailto:" + index["person"]["email"], url
        assert all(n == 1 for n in Counter(el["id"] for el in page.select("[id]")).values()), url
        for block in page.select('script[type="application/ld+json"]'):
            assert json.loads(block.string)["@type"]
        assert not page.select('meta[content*="noindex"]')
        for user_agent in ("OAI-SearchBot", "Googlebot", "Bingbot", "OtherBot"):
            assert robots.can_fetch(user_agent, url), (user_agent, url)
    links = 0
    for url, page in pages.items():
        for tag in page.select("a[href], link[href], img[src], script[src]"):
            link = urlsplit(urljoin(url, tag.get("href", tag.get("src"))))
            if link.netloc != urlsplit(host).netloc:
                continue
            links += 1
            assert target(root, link.path).is_file(), (url, str(link))
            if link.fragment:
                assert pages[urljoin(host, link.path)].find(id=link.fragment), (url, str(link))

    llms = (root / "llms.txt").read_text()
    assert "/zh/" not in llms
    assert "mailto:" + index["person"]["email"] in llms
    person = json.loads(pages[host].select_one('script[type="application/ld+json"]').string)
    assert person["mainEntity"]["email"] == index["person"]["email"]
    assert person["mainEntity"]["alternateName"] == index["person"]["alternate_names"]
    assert "袁宇嵩" in index["person"]["alternate_names"] and "袁宇嵩" in llms
    home = pages[host].select_one(".home")
    assert not home.select("p:not(h2 ~ p) strong, p:not(h2 ~ p) b")
    resource_page = pages[urljoin(host, "resources/")]
    resources = resource_page.select_one(".resources")
    expected_links = [
        "https://doi.org/" + index["archives"]["mars"]["doi"],
        index["archives"]["tsi"]["repository"],
        *(tool["repository"] for tool in index["tools"]),
    ]
    assert [a["href"] for a in resources.select("a[href]")] == expected_links
    assert not resources.select("pre, code") and resources.find(id="tsi")
    records = (json.loads(block.string) for block in resource_page.select('script[type="application/ld+json"]'))
    dataset = next(record for record in records if record["@type"] == "Dataset")
    assert {f["contentUrl"] for f in dataset["distribution"]} == {
        f["url"] for f in index["archives"]["mars"]["files"]
    }
    cv_url = index["cv"]["url"]
    assert cv_url == index["person"]["github"] + "/cv" and cv_url in llms
    assert person["mainEntity"]["subjectOf"]["url"] == cv_url
    assert not (root / "files/cv.pdf").exists() and not (root / "cv/index.html").exists()
    for url, page in pages.items():
        for location in ("nav", ".sidebar"):
            assert page.select_one(f'{location} a[href="{cv_url}"]').get_text(strip=True) == "CV", url
    assert pages[urljoin(host, "sitemap/")].select_one(f'.index a[href="{cv_url}"]')
    for paper in index["publications"]:
        url = paper["url"]
        path = target(root, urlsplit(url).path).parent
        assert json.loads((path / "metadata.json").read_text()) == paper
        page = pages[url]
        summary = (path / "summary.md").read_text()
        assert "Manuscript §§" not in summary and "Manuscript sections" not in summary
        cff = yaml.safe_load((path / "citation.cff").read_text())
        if schema:
            import jsonschema
            jsonschema.validate(cff, json.loads(schema.read_text()))
        ref = cff["preferred-citation"]
        bib = next(iter(parse_file(str(path / "citation.bib")).entries.values()))
        article = json.loads(page.select_one('script[type="application/ld+json"]').string)
        assert article["@type"] == "ScholarlyArticle"
        def meta(key):
            return [item["content"] for item in page.select(f'meta[name="citation_{key}"]')]
        assert page.select_one("h1").get_text().strip() == paper["title"]
        assert meta("title") == [paper["title"]] == [article["headline"]] == [ref["title"]]
        assert meta("journal_title") == [paper["journal"]] == [bib.fields["journal"]]
        assert meta("author") == [f"{p['family']}, {p['given']}" for p in paper["authors"]]
        assert [str(p) for p in bib.persons["author"]] == meta("author")
        assert [p["orcid"] for p in ref["authors"]] == meta("author_orcid")
        assert [p["sameAs"] for p in article["author"]] == meta("author_orcid")
        assert page.select_one("#abstract p").get_text() == article["abstract"] == paper["abstract"]
        assert "section.source" not in summary
        assert all("source" not in section for section in paper["sections"])
        assert paper["abstract"] in summary and paper["rights_notice"] in summary
        assert page.select_one(".notice").get_text() == paper["rights_notice"]
        assert [li.get_text() for li in page.select("#key-points li")] == paper["key_points"]
        assert all(key in summary for key in paper["key_points"])
        assert page.select_one("#bibtex").get_text().strip() == (path / "citation.bib").read_text().strip()
        if paper.get("plain_language_summary"):
            assert paper["plain_language_summary"] in summary
            assert paper["plain_language_summary"] in pages[urljoin(host, "research/")].get_text()
        figures = paper.get("figures", [])
        assert len(page.select("figure.paper-figure")) == len(figures)
        assert len(article.get("image", [])) == len(figures)
        for fig, image in zip(figures, article.get("image", [])):
            num = fig["number"]
            assert image["contentUrl"] == fig["url"] and image["caption"] == fig["caption"]
            assert fig["url"] in summary and fig["caption"] in summary
            png = target(root, urlsplit(fig["url"]).path)
            with png.open("rb") as f:
                header = f.read(24)
            assert header.startswith(b"\x89PNG") and unpack(">II", header[16:24]) == (fig["width"], fig["height"])
            block = page.find(id=f"figure-{num}")
            assert fig["caption"] in block.figcaption.get_text()
            assert urljoin(url, block.img["src"]) == urljoin(url, block.a["href"]) == fig["url"]
            assert block.img["alt"] == fig["alt"]
        for section in paper["sections"]:
            assert page.find(id=section["id"])
            for item in section.get("items", []):
                assert item["text"] in page.find(id=section["id"]).get_text()
                assert item["text"] in summary
            for eq in section.get("equations", []):
                assert eq["tex"] in summary
                assert page.find("annotation", string=eq["tex"]), eq["tex"]
        for name in ("metadata.json", "summary.md", "citation.bib", "citation.cff"):
            assert url + name in llms
        pdf = (path / "accepted.pdf").exists()
        assert meta("pdf_url") == ([url + "accepted.pdf"] if pdf else [])
        assert paper["accepted_manuscript_url"] == (url + "accepted.pdf" if pdf else None)
        assert ("encoding" in article) == pdf
        assert all(("accepted.pdf" in text) == pdf for text in [str(page), summary, llms])
        assert meta("doi") == ([paper["doi"]] if paper["doi"] else [])
        assert paper["doi"] == bib.fields.get("doi") == ref.get("doi")
        if paper["doi"]:
            doi_url = "https://doi.org/" + paper["doi"]
            assert article["identifier"] == article["sameAs"] == doi_url
            assert doi_url in summary and doi_url in llms
            assert page.select_one(".article-doi a")["href"] == doi_url
            listing = pages[urljoin(host, "publications/")]
            assert listing.select_one(f'.article-doi a[href="{doi_url}"]')
        if paper["status"] == "accepted":
            assert not meta("publication_date") and "datePublished" not in article
            assert ref["status"] == "in-press" and bib.fields["year"] == "in press"
        else:
            assert meta("publication_date") == [paper["published_on"].replace("-", "/")]
            assert article["datePublished"] == ref["date-published"] == paper["published_on"]
            assert bib.fields["year"] == str(ref["year"])
    print(f"{root}: {len(pages)} HTML pages, {links} local links, {len(index['publications'])} paper(s) verified")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("root", nargs="?", default=Path("_site"), type=Path)
    cli.add_argument("--cff-schema", type=Path)
    args = cli.parse_args()
    verify_site(args.root, args.cff_schema)
