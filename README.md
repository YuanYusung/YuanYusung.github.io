# Yusong Yuan · 袁宇嵩

Source for [yuanyusung.github.io](https://yuanyusung.github.io/), an English-language academic site built with Jekyll and GitHub Pages. Navigation, article text, equations, references, data links and original figures remain available with scripts disabled.

The navigation, sidebar and machine-readable profiles link directly to the [CV repository](https://github.com/YuanYusung/cv). Maintain both PDFs there. The shared link is configured in [the navigation data](_data/navigation.yml).

## Update the Monterey Bay article

The [paper record](_publications/2026JB035393.md) supplies the article pages, citation files, site index and discovery metadata. The site uses the Academic Pages masthead, author sidebar, theme and footer. The publication URL is `/publications/2026JB035393/`. The number in the path is a manuscript identifier.

1. When the author accepted manuscript is ready, check the title, author list, full abstract and three key points against the final file. Include the applicable AGU notice on its first screen. Use the accepted author version without publisher typesetting, reviewer material or tracked changes.
2. Place it at `publications/2026JB035393/accepted.pdf`. Jekyll will detect the file and add the download links, the Scholar `citation_pdf_url` tag, JSON-LD encoding, metadata URL and links from Markdown and `llms.txt`. Use a clean rebuild after adding or removing the PDF.
3. The paper record contains the author-supplied DOI. Check the DOI link when the journal publishes the article. The article, dataset and software have separate identifiers.
4. Once the journal publishes the paper, set `status: published`, add the quoted ISO date `published_on`, and fill in `volume` and `article_number` from the journal. Check the copyright year and update the notice inside the PDF too. The template switches the page notice and citation on publication. The acceptance date stays in `accepted_on`.

The accepted-stage credit line currently uses 2026, the year of the copyright transfer. See the [AGU self-archiving policy](https://www.agu.org/publications/authors/policies) and [Google Scholar inclusion guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html). The published citation date is deliberately omitted while the paper is in press.

## Discovery and reuse

The built article directory contains the HTML page, `summary.md`, `metadata.json`, `citation.bib`, `citation.cff`, and the optional PDF. The source `summary.txt` has a Markdown permalink so Jekyll serves the actual Markdown text. CFF 1.2 uses a bibliographic metadata dataset as the container and specifies the journal article in `preferred-citation`.

- `/research.json` contains publications, versioned archives, software and talks. `/llms.txt` is a short guide to these resources.
- `/robots.txt` permits public crawlers, including OAI-SearchBot. The wildcard rule retains the prior default access for other crawlers. [OpenAI crawler controls](https://developers.openai.com/api/docs/bots/) distinguish search from model training.
- `_data/resources.yml` holds the Zenodo versions, licenses and file hashes. `_data/software.yml` lists other public repositories. The Qiu and Qin code cited in the article is distinguished from the related TSI-Denoising package.
- `_layouts/academic.html` and `_includes/academic/` render the current site. The public talks keep their previous URLs.
- To add a similar paper, copy the record and the four output templates in the publication directory. Change the article identifier, links, resource references and publisher-specific information. Use the rights notice that applies to that work.

## Build and check

Install the Gemfile dependencies with Bundler. Build with `JEKYLL_ENV=production bundle exec github-pages build` or use `docker compose up --build` and open [the local preview](http://localhost:4000/).

Run `python scripts/check_site.py _site` after building. This optional check uses Beautiful Soup, PyYAML and Pybtex. Pass `--cff-schema /path/to/schema.json` to validate CFF using jsonschema and the [CFF schema](https://github.com/citation-file-format/citation-file-format/blob/main/schema.json).

## Equations and figures

- Run `python scripts/render_equations.py` after editing equations. Pandoc and PyYAML turn the TeX strings into MathML. The Markdown and JSON use the original TeX.
- The English research overview uses the manuscript’s Plain Language Summary. The article includes the abstract, key points, selected passages, equations and figure captions.
- The twelve PNGs in [the figures directory](publications/2026JB035393/figures/) come from the individual figure pages of the submitted manuscript. Figures 1–12 are on even pages 34–56 of the 56-page source, with captions on pages 30–32. Each full page was rendered at 1800 pixels wide without changes to the plotted content. The original PDF stays outside the site.
- The paper record contains captions, original numbers, alt text and image dimensions. Its section paragraphs reference these numbers. Some figures use native HTML disclosure controls. Figure 8 also appears on the research page. The same images and captions are available in Markdown, JSON and JSON-LD.
- Update the email in `_config.yml` for the profile and discovery files.

The site serves [Inter](https://fontsource.org/fonts/inter) 5.3.2 and [Newsreader](https://fontsource.org/fonts/newsreader) 5.3.1 from Fontsource locally. The Latin WOFF2 files and the [Inter](assets/fonts/inter-OFL.txt) and [Newsreader](assets/fonts/newsreader-OFL.txt) licenses are in `assets/fonts/`.

The underlying [Academic Pages](https://github.com/academicpages/academicpages.github.io) template is based on [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes). Its MIT license covers the template. Papers, datasets and software carry their own terms.
