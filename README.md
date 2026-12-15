# SEO Diagnostics

[![Tests](https://github.com/kimtanong/seo-diagnostics/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/seo-diagnostics/actions/workflows/tests.yml)

Offline sitemap and robots.txt checker for developers. Checks XML structure, same-origin absolute URLs, duplicate entries and sitemap declarations. No network requests or website modifications.

## Install from PyPI

```sh
python -m pip install seo-diagnostics
```

[Public PyPI distribution](https://pypi.org/project/seo-diagnostics/) · Initial published version: 0.2.0.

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
