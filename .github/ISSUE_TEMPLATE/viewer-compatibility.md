---
name: PDF viewer compatibility
about: Report how your viewer displays the public signed sample or a PDF from a disposable vault.
title: "[Viewer] "
---

### Quick test (no installation needed)

1. Download the [original and signed sample PDFs](https://github.com/Benhaman9/obsidian-pdf-digital-signature/tree/main/docs/signing-demo).
2. Open both in the same viewer. Look for a signatures panel, certificate status, and any visible change to the pages, links or outline.
3. The valid signature and the trust status are separate. The sample uses a disposable self-signed certificate, so an untrusted signer is expected. Please **do not** add it to your trusted certificates.

### What did you see?

- OS and version:
- PDF viewer and version:
- Was the signature detected in the signed PDF?
- Integrity status (valid, invalid, or not shown):
- Certificate trust status (trusted, untrusted, or not shown):
- Did pages, contents links or bookmarks differ from the original?
- Exact warning, if any (redact paths and identities):

If you reproduced this with the plugin, optionally add Obsidian and plugin versions and whether you used Export and sign or signed an existing PDF. Say whether the input came from native Export to PDF or another named exporter. A passing result is useful too.

**Public report:** use the bundled examples or synthetic files only. Do not upload personal documents, private keys, certificate bundles, passwords, vault paths or confidential screenshots.
