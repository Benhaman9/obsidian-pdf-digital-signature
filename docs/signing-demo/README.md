# Try a signed PDF before installing

Compare the [original PDF](expedition.pdf) with the [signed copy](expedition.signed.pdf). The field notes are fictional, and the copy uses a disposable, self-signed test certificate. Do not import it as trusted.

```sh
pdfsig -nocert expedition.pdf
pdfsig -nocert expedition.signed.pdf
```

The original has no signatures. For the copy, Poppler 25.03.0 reported a valid signature covering the entire document. The rendered pages, extracted text and table-of-contents destinations matched. The `-nocert` flag skips certificate validation; this does not prove the signer’s identity or legal validity.

To reproduce with your own sample, export a test note to PDF, select **Integrity signature**, and run **Digitally sign an existing PDF...**. The original stays in place. Run **Check PDF signature integrity** on the new copy.

We generated this sample using the PDF module of [Document Exporter 1.1.2](https://github.com/rogerdigital/document-exporter/tree/bb862c8) in Chromium with Obsidian and Electron interfaces simulated. Signing used PDF Digital Signature v1.2.5. This is a manual two-step workflow, not automatic integration or endorsement.

[Plugin directory](https://community.obsidian.md/plugins/pdf-digital-signature) · [Quick start](../../README.md#quick-start-sign-a-copy-and-verify-it)
