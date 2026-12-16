# SEO Diagnostics

[![PyPI version](https://img.shields.io/pypi/v/seo-diagnostics)](https://pypi.org/project/seo-diagnostics/) [![Package checks](https://github.com/kimtanong/seo-diagnostics/actions/workflows/package.yml/badge.svg?branch=main)](https://github.com/kimtanong/seo-diagnostics/actions/workflows/package.yml)

[![Tests](https://github.com/kimtanong/seo-diagnostics/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/seo-diagnostics/actions/workflows/tests.yml)

Offline sitemap and robots.txt checker for developers. Checks XML structure, same-origin absolute URLs, duplicate entries and sitemap declarations. No network requests or website modifications.

## Install from PyPI

```sh
python -m pip install seo-diagnostics
```

[Public PyPI distribution](https://pypi.org/project/seo-diagnostics/) · Initial published version: 0.2.0.

## Try it in a minute

Try the checker without contacting a live website. Create an empty working directory and save these fictional fixtures:

```sh
printf '%s\n' '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://example.com/</loc></url></urlset>' > sitemap.xml
printf 'User-agent: *\nAllow: /\nSitemap: https://example.com/sitemap.xml\n' > robots.txt
seo-diagnose https://example.com https://example.com/sitemap.xml sitemap.xml robots.txt
```

This valid example should exit 0. It tests document consistency, not indexing or live crawler access.

## Install from source

From a cloned repository in a virtual environment:

```sh
python -m pip install .
seo-diagnose https://example.com https://example.com/sitemap.xml examples/sitemap.xml examples/robots.txt
```

The source distribution is available via GitHub Releases after successful package checks.

[Tutorial: Checking a sitemap before submitting it to a search engine](docs/sitemap-validation.md)

## Usage

Python 3.9+; standard library only.

```sh
python diagnose.py https://example.com https://example.com/sitemap.xml examples/sitemap.xml examples/robots.txt
python -m unittest -v
```

Exit 0 = no detected issues, 1 = issues, 2 = invalid input. Supports a UTF-8 XML urlset, not sitemap indexes or gzip. Input limit: 5 MiB. Does not verify crawler access, robots rules, canonical tags or actual indexing. See the live CI status above for test results.

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE). Issues and pull requests welcome.
