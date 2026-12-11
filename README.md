# VA claims evidence checklist

A small tool that helps a Veteran Service Officer see which evidence a claim still needs, using a fictional veteran profile.

[![tests](https://github.com/quintoncolemantech-dev/va-claims-checklist/actions/workflows/tests.yml/badge.svg)](https://github.com/quintoncolemantech-dev/va-claims-checklist/actions/workflows/tests.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

![Demo](docs/demo.gif)

## Claim types covered
| Claim | Form |
| --- | --- |
| Initial disability compensation | VA Form 21-526EZ (Intent to File: 21-0966) |
| Mental health condition from an in-service event | 21-526EZ + 21-0781 |
| Increase | 21-526EZ |
| Supplemental claim | 20-0995 (Higher-Level Review: 20-0996) |

Form numbers were checked on VA.gov in December 2026.

## Important
This is an organizing aid, **not legal advice**. Requirements change; always confirm on [VA.gov](https://www.va.gov/) and work with an accredited representative. The example profile is fictional.

## Run it
```bash
python -m checklist.cli examples/sample_veteran.json
pip install -r requirements-dev.txt && pytest -q
```

## License
MIT
