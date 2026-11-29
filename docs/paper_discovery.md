# Discover local papers

Use Zotero Desktop as a read-only source for every bibliographic item and its already-local PDFs.

## Requirements

- Zotero 10 running
- Local API enabled in **Settings > Advanced**
- An already-local stored PDF only if you need to use the file; discovery also returns items without one
- Python 3.13 or newer

No Zotero Web API key. No internet connection.

## Add ZotMD to your project

```bash
uv add 'zotmd>=0.6,<0.7'
```

`uv tool install zotmd` installs the CLI in an isolated environment. A Python project that imports ZotMD needs its own dependency.

## Library coverage

`iter_papers()` reads every non-trashed top-level bibliographic item in the personal library. Collections and tags do not filter the snapshot. Standalone notes and attachments are excluded.

Open any on-demand PDF once when you want Zotero to store it locally. Missing, linked, invalid, and ambiguous PDF candidates remain visible through diagnostics; ZotMD does not download or repair them.

## Read one snapshot

```python
from zotmd import iter_papers

for paper in iter_papers():
    attachment = paper.primary_pdf
    if attachment is None:
        continue

    fingerprint = attachment.fingerprint()
    print(paper.key, fingerprint.sha256)
```

In 0.5, `iter_papers(tag=...)` selected papers by exact manual tag. In 0.6 that call raises `TypeError`. To keep the old selection, call `iter_papers()` and process only papers where `any(t.type == 0 and t.name == wanted_tag for t in paper.tags)`. Discovery validates the complete snapshot and closes the HTTP client before returning it.

`primary_pdf` is present only when the paper has one usable PDF and no blocking diagnostic. `fingerprint()` validates the file identity and reads its bytes.

## Next

- [Paper records](paper_source_api.md): imports, fields, identifiers, and ordering
- [PDFs, diagnostics, and failures](paper_files.md): eligibility, fingerprints, diagnostic codes, and exceptions
- [Troubleshooting](troubleshooting.md): connection and unavailable-file fixes
