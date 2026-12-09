# etymography

one database, several views for exploring it. start at a modern word, work back to its roots, find other words that share a root.

database: data.json, schema-01.md, validate.py
status: messy bulk import in progress, no hand-checking required. families are curated or imported, see schema.

views: force graph, 2d dasher-inspired continuous navigation, 3d waypoint spheres (parked).

live: https://wordspace.casuconsulto.click

## config

- `ETYMOGRAPHY_SITE_URL` — this site's own url, stamped into the og
  tags by `build/build-wordspace.py` and used for the live curl checks
  by `build/deploy-wordspace.sh`. default
  `https://wordspace.casuconsulto.click/`.
- `WIKTIONARY_API_BASE` — wiktionary rest api base used by
  `import/fill-glosses.py`. default
  `https://en.wiktionary.org/api/rest_v1`.
- `WIKTIONARY_PAGE_URL` — wiktionary page url prefix for the source
  links `import/fill-glosses.py` attaches. default
  `https://en.wiktionary.org/wiki/`.
- `VERCEL_SCOPE` — the vercel scope in the deploy line
  (default `ozmos`).

paths are `__file__`-relative throughout (`validate.py`,
`add-family-02.py`, `import/merge-batch-02.py`); the one-off import
scripts read `data.json` next to the repo, not an absolute workspace
path. the per-entry etymonline / wiktionary source urls in those
scripts are citation data, not app config.
