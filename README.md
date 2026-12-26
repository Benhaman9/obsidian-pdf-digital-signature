# PDF Digital Signature for Obsidian

**Sign PDFs locally in Obsidian and check whether the signed content has changed — without uploading your documents or certificates.**

Sign a PDF you already have, or add signatures and running footers to supported native PDF exports. Built for Obsidian desktop (1.13.0 or newer), with no separate signing service required.

**[Try a signed PDF now](docs/signing-demo/README.md) · [Install the plugin](#-installation) · [View releases](https://github.com/Benhaman9/obsidian-pdf-digital-signature/releases) · [Contribute](CONTRIBUTING.md)**

> **Languages / Idiomas / Lingue:**
> 🇬🇧 **English** | 🇪🇸 [Español](README.es.md) | 🇧🇷 [Português](README.pt.md) | 🇮🇹 [Italiano](README.it.md) | 🇫🇷 [Français](README.fr.md)

---

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Obsidian Plugin](https://img.shields.io/badge/Obsidian-Plugin-purple.svg)](https://obsidian.md)
**No external tools**: JavaScript / TypeScript
[![Platform: Desktop](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20ES%20%7C%20PT%20%7C%20IT%20%7C%20FR-orange.svg)]()

**PDF Digital Signature** is a lightweight plugin with **bundled JavaScript libraries** for [Obsidian](https://obsidian.md) that seamlessly integrates cryptographic digital signatures (PKCS#7 / X.509) and custom running footers into your exported PDF documents.

The signature allows a PDF reader to check whether the signed content has changed. Trust in the signer depends on the certificate and the reader’s trust settings. A self-signed certificate is not automatically trusted.

---

## Quick start: sign a copy and verify it

1. On Obsidian desktop (1.13.0 or newer), install **PDF Digital Signature** from **Settings → Community plugins** and enable it. Use a disposable PDF for this walkthrough.
2. In the plugin settings, choose **Integrity signature**. Select **Create self-signed certificate** for this test, or configure an existing PKCS#12 certificate (`.p12` or `.pfx`) and its password. Keep the certificate outside synced folders and never share it with the PDF.
3. Run **Digitally sign an existing PDF...** from the command palette. Select the unsigned PDF, review the file and certificate, and confirm. The plugin creates a separate `.signed.pdf` copy and leaves the original unchanged. This works for PDFs made by Obsidian or another app; it does not require the native export integration.
4. Open the signed copy and run **Check PDF signature integrity**. Check both the signature integrity and whether it covers the complete current file. As an independent check, run `pdfsig -nocert path/to/file.signed.pdf` (Poppler). For the untouched demo, expect **Signature is Valid** and **Total document signed**.

**PDFs exported by another plugin:** export first, then sign the saved PDF with the manual command above. Automatic signing applies to Obsidian’s supported native export flow, not every PDF an extension writes. If you intend to edit, fill, or combine documents, do that before signing; then share the verified signed copy.

The `-nocert` check deliberately skips certificate validation. A self-signed test certificate may show an unknown issuer in a viewer even when the signature is intact. Neither check proves who signed the PDF, establishes legal validity, or replaces any requirements set by your recipient.

**En español (paleta y ajustes):** **Firma de integridad** → **Crear certificado autofirmado** (solo para la prueba) → **Firmar digitalmente un PDF existente...** → **Comprobar integridad de la firma de un PDF** sobre la copia firmada.

[Try a signed PDF before installing](docs/signing-demo/README.md): compare the original and the signed copy in your own reader.

## ✨ Features

- 🔏 **True Cryptographic Signatures (PKCS#7):**
  X.509 (`.pfx` / `.p12`). Detects changes to signed content; it does not prevent editing the PDF.
- 📄 **Running Footers on Every Page:**
  Stamps your name (or custom text) on the bottom-left and running page numbers (`page / total`) on the bottom-right across all pages.
- 🎛️ **Independent Export Controls:**
  Choose cryptographic signing, signer name, and page numbering separately for each PDF. Your choices are remembered as defaults.
- ⚡ **Portable with Bundled Libraries:**
  Built entirely in pure TypeScript/JavaScript (`node-forge` + `pdf-lib` + `@signpdf`). No Python, no OpenSSL, no terminal commands required.
- 🌐 **Multi-Language Support (i18n):**
  Full translations in **English (`en`)**, **Spanish (`es`)**, **Portuguese (`pt`)**, **Italian (`it`)**, and **French (`fr`)**, automatically matching your Obsidian display language.
- ⏳ **Certificate Expiration Warnings:**
  Monitors certificate validity and shows proactive alerts when your certificate has **30 days or less remaining**, so you can configure a current certificate.
- 🎛️ **Native Integration:**
  Hooks directly into Obsidian's built-in **"Export to PDF"** dialog with three independent controls that remember your preferences.
- ⏱️ **Automated Post-Processing:**
  Waits for a stable, complete PDF within the configured deadline (15 seconds by default), validates and signs it, and opens the result when enabled.
- 🔑 **Built-in Certificate Generator:**
  Don't have a commercial certificate yet? Generate a self-signed 3-year certificate with 1 click directly in the plugin settings.
- 🛡️ **100% Private & Offline:**
  Everything runs locally on your machine. No telemetry, no network calls.

---

## Choosing how to sign

- **Certify — no changes allowed** is an explicit choice: it adds a DocMDP certification policy with permission `P=1`. Compatible readers can reject later changes against that policy. Software that ignores it can still edit the PDF.
- **Integrity signature** signs the current revision without certification. A reader may report the original signature as cryptographically valid while also reporting later revisions; inspect the current document's modification status.
- **Country or legal context** changes guidance only, not your certificate, identity, format or legal status. Check the recipient's requirements.

Configure an existing `.pfx`/`.p12` and its password, or explicitly create a self-signed certificate using Settings. Missing certificates are not silently replaced. Self-signed certificates can help with personal integrity checks; recipients must establish trust separately.

Use **Check PDF signature integrity** from the command palette or PDF file menu. It checks supported signatures and complete-file coverage, detecting appended bytes. Unsupported structures receive an explicit unsupported result. It does not validate trust chains, revocation, trusted timestamps, permitted modifications, PAdES compliance or legal sufficiency. For optional independent validation and trust configuration, see [pyHanko's guide](https://docs.pyhanko.eu/en/latest/cli-guide/validation.html).

Trusted timestamps, PAdES T/LT/LTA, provider tokens and remote signing are unsupported. PAdES B compliance is not claimed. Technical profiles differ from legal signature categories.

References: [ETSI PAdES](https://www.etsi.org/deliver/etsi_EN/319100_319199/31914201/01.02.01_60/en_31914201v010201p.pdf), [European Commission FAQ](https://ec.europa.eu/digital-building-blocks/sites/spaces/DIGITAL/pages/880312429/eSignature%2BFAQ), [Chile — Law 19,799](https://www.bcn.cl/leychile/navegar?idNorma=196640), [UK ICO](https://ico.org.uk/for-organisations/guide-to-eidas/qualified-trust-services/), [US — 15 USC 7001](https://uscode.house.gov/view.xhtml?req=%28title%3A15+section%3A7001%28c%29+edition%3Aprelim%29).

## 🚀 How It Works

1. Open any note in Obsidian and trigger the native **Export to PDF** dialog (`Ctrl + P` / `Cmd + P` ➔ *Export to PDF*).
2. Choose any combination of the three added options: cryptographic signing, signer name, and page numbering.
3. Click **Export to PDF** and select your destination.
4. The plugin automatically:
   - Prints the note with your name on the footer of every page.
   - Waits for and validates the completed PDF, displaying its current phase.
   - Seals the document with your `.pfx` certificate.
   - Opens the signed PDF in your default viewer when enabled.

---

## 🛠️ Installation

### Method 1: Obsidian Community Plugins (Recommended)
1. Open Obsidian **Settings** ➔ **Community plugins**.
2. Search for **PDF Digital Signature**.
3. Click **Install**, then **Enable**.

### Method 2: Via BRAT (Beta Reviewer's Auto-update Tool)
1. Install the **BRAT** community plugin in Obsidian.
2. In BRAT settings, choose **Add Beta plugin**.
3. Paste: `https://github.com/Benhaman9/obsidian-pdf-digital-signature`
4. Click **Add Plugin** and enable it.

### Method 3: Manual Installation
1. Download `main.js`, `manifest.json`, and `styles.css` from the [Latest Release](https://github.com/Benhaman9/obsidian-pdf-digital-signature/releases).
2. Create a folder named `pdf-digital-signature` in your vault's `.obsidian/plugins/` directory.
3. Copy the 3 downloaded files into that folder.
4. Reload Obsidian and enable the plugin under **Community plugins**.

---

## ⚙️ Configuration

In Obsidian's **Settings** ➔ **PDF Digital Signature**:

| Setting | Description | Default |
| :--- | :--- | :--- |
| **Cryptographically sign by default** | Applies the PKCS#7 signature independently from footer content. | `true` |
| **Show signer name by default** | Whether the signer name appears at the bottom-left. | `true` |
| **Signer name (Running footer)** | The text displayed when the signer-name option is enabled. | `Name of Signer` |
| **Display page number** | Displays `page / total` on the bottom-right. | `true` |
| **Maximum export wait** | Deadline for a complete, stable PDF; configurable from 5 to 60 seconds. | 15 seconds |
| **Open PDF after signing** | Automatically opens your default PDF viewer once signed. | `true` |
| **Certificate file path** | Existing paths are retained; new certificates use a local directory outside the vault. | Per-vault local path outside the vault |
| **Certificate password** | Password used to decrypt your certificate. | Randomly generated on first load |
| **Reason / Location** | Signature metadata displayed in Adobe Acrobat. | Generic placeholders |

### Using an Official Certificate
If you own an accredited digital signature (such as a commercial X.509 certificate in `.p12` or `.pfx` format), keep it in a protected location outside your vault and enter its absolute path and password in the settings.

---

## Help improve the project

- [Try the public sample PDFs](docs/signing-demo/README.md) and report what your viewer shows using the [viewer compatibility template](https://github.com/Benhaman9/obsidian-pdf-digital-signature/issues/new?template=viewer-compatibility.md).
- [Report a bug or suggest an improvement](https://github.com/Benhaman9/obsidian-pdf-digital-signature/issues/new/choose). Please use synthetic or public sample files only.
- [Contribute translations, documentation, tests or code](CONTRIBUTING.md).

If the plugin helps you, consider starring the repository so other Obsidian users can discover it. Feedback and reproducible test results are equally welcome.

### Related open-source projects by the maintainer

- [Unique Suite](https://github.com/Benhaman9/unique-suite): a university workspace, notes and agenda plugin for Obsidian.
- [Obsidian security patch distributions](https://github.com/Benhaman9/obsidian-security-patches): independent, reproducible security editions of community plugins, not official upstream releases.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

Made with ❤️ by [Benjamín Alcalde G.](https://github.com/Benhaman9)

## Certificate and signature limitations

A random password is generated on first load. You can change it before creating a certificate; a blank password is refused for new certificates. Obsidian 1.13.0 or newer is required. The password is kept in the vault's local SecretStorage instead of the plugin's `data.json`; existing passwords are migrated when the plugin loads. Configure it separately on each device. Older vault backups or sync history may still contain the former plaintext value, so review those copies and rotate the certificate if it was exposed. Creating a self-signed certificate never overwrites the configured certificate. Expired or not-yet-valid certificates cannot be used to sign. Existing signed PDFs are rejected because this plugin rewrites the PDF rather than adding an incremental signature. The signature uses `adbe.pkcs7.detached`; full PAdES profile conformance, trusted timestamps and long-term validation are not claimed.

Malformed PDF objects are rejected rather than recovered during signing. XRef
streams are checked before allocating entries: safe counts and byte widths,
enough decoded bytes, and at most 100,000 entries per stream. Widths above four
bytes are unsupported by the pinned parser's bitwise implementation. These
limits prevent the reviewed count-amplification path. Version 1.0.13 also caps
decoded stream buffers at 64 MiB each and 128 MiB of cumulative buffer growth
per document load, before allocation, across supported decoding filters.
Documents exceeding these limits fail explicitly. These are parser allocation
guards, not a total process-memory or CPU limit on every PDF feature.

[Adobe: certificate trust](https://helpx.adobe.com/acrobat/using/trusted-identities.html) · [Signing library](https://github.com/vbuch/node-signpdf)

## Local file access

This desktop plugin uses Node filesystem APIs to sign the export destination selected by the user and to read the configured PKCS#12 certificate, including paths outside the vault. New certificate locations default outside the vault to reduce accidental sync exposure. The fallback PDF picker enumerates vault file paths and filters them to PDFs; it does not read every file's contents. Signing, certificate generation, and signature inspection run locally without network requests.

## Help test your PDF viewer

[Try the public sample PDFs](docs/signing-demo) and [report what your viewer shows](https://github.com/Benhaman9/obsidian-pdf-digital-signature/issues/new?template=viewer-compatibility.md). Both passing and failing results are useful. Include your viewer and version, and distinguish document integrity from certificate trust. Use only the public samples or synthetic files, never private documents or keys.

## Build and release checks

Use Node 24, then run `npm ci`, `npm run lint`, `npm run typecheck`, `npm run check:api`, `npm run build`, and `npm test`. The official Obsidian ESLint configuration is checked with zero warnings. The build rejects an installed `node-forge` version that differs from the pinned dependency, so stale dependencies cannot silently enter a release.

Settings use searchable definitions on the minimum supported version, Obsidian 1.13.0. The certificate-password row retains its SecretStorage handler rather than automatic JSON persistence.

To release, push the version commit and matching tag, create a draft GitHub release, and dispatch the **Build, attest, and publish release** workflow with that tag. The workflow checks the bundle against the committed source, runs the checks, uploads the three assets, creates provenance attestations, and publishes the draft only after those attestations exist. Disable its `publish` input to inspect the attested draft first. Verify a downloaded asset with `gh attestation verify main.js --repo Benhaman9/obsidian-pdf-digital-signature`.

## Previous release details

## Changes in 1.2.5

Requires Obsidian 1.13.0 or newer, matching the declarative settings refresh API used by this plugin. An independent TypeScript-symbol compatibility check now runs before every build and release; feature guards and ESLint suppression comments cannot bypass it. Historical releases retain their original minimum versions in versions.json.

Third-party copyright and license notices are included in the distributed main.js and in [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt). node-forge is used under its BSD-3-Clause option. Bundled libraries include pdf-lib, its font/image/compression dependencies, tslib, node-forge, and the @signpdf packages.

## Changes in 1.2.0

On a new installation, explicitly choose Integrity signature or Certify before signing; the choice is remembered. Existing saved choices are preserved. Certify requests no later changes under DocMDP P=1; compatible readers evaluate that policy, but software can still edit a PDF.

New self-signed certificates use a local directory outside the vault, separated by vault. Existing certificate paths are preserved and files are not moved. Settings warn if a certificate is inside the vault, linked into it, or its location cannot be established. Review sync and backup exposure even when a path appears external. New PKCS#12 files encrypt the private key with AES-256/PBES2, PBKDF2 with SHA-256 PRF and 100,000 iterations. The node-forge writer still uses HMAC-SHA1 for the container MAC; this limitation is disclosed without claiming a modern MAC.

Export signing waits for a stable, complete PDF and validates it instead of sleeping for a fixed delay. The default deadline is 15 seconds, configurable from 5 to 60. Export integration is isolated in an adapter; when unsupported, manual PDF commands remain available. Verification presents signed-revision integrity and current-file coverage separately; trust, revocation and trusted timestamps are explicitly not checked.

Interoperability fixtures include synthetic PDFs generated independently with pyHanko and independently verified expected results. A real PDF containing two digital signatures is reported as unsupported by this limited checker. This is not a claim of universal interoperability, certificate trust or legal sufficiency. Incremental signing, TSA services and trust-list validation are not supported.


## Signing and checking in 1.1.1

Use the PDF file's context menu or the commands for the active PDF to sign or check it. Signing an existing PDF opens a review of the file, certificate and signature mode, then creates a new .signed.pdf copy (with a unique suffix if needed); the original is preserved. Exported PDFs are signed after export. If a file changes while waiting in the signing queue, the job is refused so the current document is not signed with stale settings. If Windows blocks replacement of an exported PDF, the plugin creates a signed .signed.pdf copy without forcing a write to the locked file; the displayed filename and the PDF opened afterwards refer to that copy.

Certificate details show the subject, issuer and SHA-256 fingerprint stated by the certificate, plus whether it is self-signed. These details help identify the configured certificate; they do not establish identity or trust. Creating a self-signed certificate is an explicit Settings action. If the configured file exists, a new file is chosen and the previous certificate is preserved; this does not renew a provider-issued certificate.

Input limits are 64 MiB per PDF and 4 MiB per PKCS#12 certificate. Signed output is also limited to 64 MiB; a PDF close to the input limit can be rejected after signing increases its size. Before saving, every generated signature must pass the plugin's local cryptographic and complete-file coverage checks. This is an integrity check, not a trust or legal assessment.
