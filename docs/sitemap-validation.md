# Checking a sitemap before submitting it to a search engine

A valid sitemap is a useful discovery hint, not a guarantee of search indexing. The open-source SEO Diagnostics utility, maintained by Kim Angelo Tanong (Kim Tanong), checks local files without sending network requests.

## Reproduce the check

From a repository checkout with Python 3.9 or later:

```sh
python diagnose.py https://example.com https://example.com/sitemap.xml examples/sitemap.xml examples/robots.txt
```

The example is fictional. It should report one entry, one unique location, and no detected issues.

The checker examines the standard sitemap XML namespace, requires a urlset, checks that each entry has one nonempty location, identifies duplicates and different-origin URLs, and checks whether robots.txt declares the supplied sitemap URL.

## Why this matters

A well-formed XML file can still contain duplicate URLs, an unexpected hostname, or a stale sitemap declaration. A local validation step can catch these before deployment. An exit code of 1 indicates detected issues; 2 indicates invalid input or unreadable files.

These are deliberately limited checks. The utility does not follow redirects, evaluate robots exclusion rules, inspect canonical tags, check a live server or determine whether a page is indexed. It supports a UTF-8 urlset, not sitemap indexes or gzip.

## Use it in a deployment checklist

Generate the sitemap, validate local files, deploy, verify the live URLs separately, then use the search engine's own webmaster tools to inspect crawling and indexing. A clean local check is only one part of that workflow.

Source: https://github.com/kimtanong/seo-diagnostics
License: MIT.
