# Contributing to PDF Digital Signature

Thanks for helping make local PDF signing and verification more reliable for Obsidian users. You do not need to be a cryptography specialist to contribute.

## Useful first contributions

- Try the [public sample PDFs](docs/signing-demo/README.md) in a desktop PDF viewer; use the [compatibility report template](https://github.com/Benhaman9/obsidian-pdf-digital-signature/issues/new?template=viewer-compatibility.md).
- Improve a translation, installation instruction or accessibility label. The project supports English, Spanish, Portuguese, Italian and French.
- Report a reproducible problem with a synthetic PDF and the exact plugin/Obsidian versions.
- Suggest an improvement by explaining the actual workflow you need, not just a preferred implementation.

**Never upload a private PDF, a certificate, a private key, a certificate password, or a screenshot containing confidential material.** Public samples or locally generated synthetic files are enough. Do not post vulnerability details or private proof-of-concept material in a public issue.

## Local development

Use Node.js 24. Fork the repository, create a branch, and run:

```sh
npm ci
npm run lint
npm run typecheck
npm run check:api
npm run build
npm test
```

For changes to the export integration or print layout, also run `npm run test:integration` and describe any manual Obsidian desktop test (use a disposable vault and test PDF).

Before proposing changes to signing or verification, read the [limitations in the README](README.md). Signature integrity, current-file coverage and certificate trust are different questions. Do not imply legal validity, universal compatibility or PAdES compliance without appropriate evidence. Changes to parsing, certificate handling and signing need regression tests and independent verification where possible.

## Opening a pull request

Keep changes focused. Include what problem you solved, how you tested it, and any limits or compatibility concerns. For user-visible changes, include before/after behavior and screenshots when helpful, using only synthetic data. A documentation-only contribution is welcome; no build is necessary if executable code is unchanged.

Use the built-in GitHub issue and pull-request workflow; do not make a new release yourself. Releases are maintained through the repository's existing audited build and attestation workflow.

Please be constructive and respectful to users and contributors.
