# Yuan Yusong's Academic Website

Source code for [yuanyusung.github.io](https://yuanyusung.github.io), the personal academic website of Yuan Yusong.

The site presents research interests in dense-array seismology, distributed acoustic sensing, surface-wave processing, and seismic imaging, together with talks and professional information.

## Site structure

- `_pages/about.md`: home page and biography
- `_pages/research.md`: research interests and current work
- `_talks/`: talks and presentations
- `_config.yml`: site-wide identity, links, and build settings
- `_data/navigation.yml`: top navigation

The repository retains optional Academic Pages support for publications, teaching, a portfolio, blog posts, and CV pages. These sections are unpublished until real content is added and `published: false` is removed from the corresponding page.

## Local preview

With Docker installed:

```bash
docker compose up --build
```

Then open [http://localhost:4000](http://localhost:4000).

To run a one-time production build:

```bash
docker compose run --rm jekyll-site \
  jekyll build --config _config.yml,_config_docker.yml
```

## Adding content

Add Markdown files to the relevant collection:

- `_talks/`
- `_publications/`
- `_teaching/`
- `_portfolio/`
- `_posts/`

The scripts and notebooks under `markdown_generator/` can generate publication and talk entries from TSV data. The talk map utilities remain available but are unpublished by default.

## Credits

This site is built with [Jekyll](https://jekyllrb.com) and [Academic Pages](https://github.com/academicpages/academicpages.github.io), which is based on [Minimal Mistakes](https://mademistakes.com/work/minimal-mistakes-jekyll-theme/). The original theme code remains available under the repository's MIT license.
