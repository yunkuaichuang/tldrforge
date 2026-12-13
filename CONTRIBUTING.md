# Contributing to tldrforge

Small, focused contributions merge easiest: method refinements with before/after examples, invented samples in more languages, offline-template improvements.

Ground rules: zero dependencies (Python 3.9+ stdlib only); keys from environment variables only, never printed or committed; no invented proof in examples; no real user content.

Test what you touch:

```bash
python3 -m py_compile cli.py
```

```bash
python3 cli.py --input examples/sample.txt --offline
```

By contributing you agree your contribution is licensed under the [MIT License](LICENSE).
