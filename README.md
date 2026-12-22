# Scanly UAE — QR SaaS starter (beta)

A self-hosted PHP / JavaScript starter inspired by common QR SaaS workflows, with an original visual design. Scanly is a provisional brand, not an assertion of domain or trademark availability. A public beta is deployed for pilot testing, not a production-hardened SaaS.

**Live beta:** [Scanly UAE on Hostinger](https://honored-lightskyblue-starling-87.hostingersite.com/) — temporary URL; do not print permanent dynamic QR codes until the final domain is configured.

## Included
- Public marketing homepage, illustrative AED plans, responsive dashboard.
- Account registration, login/logout and isolated QR libraries.
- Static QR encoding in the browser; dynamic HTTP(S) redirect URLs with stable IDs and editable destinations.
- 17 creation presets: website, PDF link, WhatsApp, vCard, Wi-Fi, menu link, social, gallery link, video link, maps, reviews, app link, email, SMS, event link, payment link and text. URL-based presets require an existing destination. Wi-Fi, vCard, email, SMS and text are static only.
- Foreground/background colours, square/round/dot patterns, optional embedded logo, SVG and 1600px PNG exports, browser print/PDF workflow.
- Search, editing, dynamic pause/resume, deletion; aggregate redirect counts by UTC day and approximate device type.
- No third-party QR generation service; QR code generation is bundled locally.

## Deploy on Hostinger or compatible PHP hosting

### Automatic deployment (Hostinger)

Hostinger is connected to `brandrootsdigital/scanly` with automatic deployments enabled. Its deployment configuration is:

| Setting | Value |
| --- | --- |
| Repository | `brandrootsdigital/scanly` |
| Branch | `main` |
| Source directory | `public` |
| Destination | `public_html` |
| Auto-deployment | Enabled |

Push updates to `main` (prefer reviewing changes and running the smoke tests before merging). Hostinger fetches the selected source directory automatically; check the deployment history and test the live beta after updates. This is a pilot and the automatic deployment is not currently gated on successful CI. Do not store data, secrets, Git metadata, tests, or deployment ZIPs in the `public/` tree. The server retains its private runtime data in a sibling `scanly-private` directory outside the web root.

The source config uses the current canonical Hostinger HTTPS URL when requested through that domain, and allows a `SCANLY_BASE_URL` environment override for other installations.

### Manual deployment fallback

Build a deployment archive with the canonical HTTPS URL:

```bash
python build-hostinger.py --base-url https://honored-lightskyblue-starling-87.hostingersite.com
```

Replace the temporary URL with your permanent domain when ready. The generated ZIP contains the public application files and third-party licence notice, with the URL set in its deployment configuration; it excludes Git metadata, tests, runtime/customer data and credentials. In Hostinger File Manager, extract the archive and move its **contents** (including hidden `.htaccess`) directly into the website's existing `public_html`. If the file manager creates a nested extraction folder, move the files up one level so that `public_html/index.php` exists. Remove the deployment ZIP from public access afterward. Back up the existing site and private data outside the document root first.

**Do not deploy the entire main branch into `public_html`.** Always deploy only the `public/` source directory or the generated web-facing archive, and preserve the existing private storage directory.

1. Set up a dedicated website/domain in your hosting control panel. Enable HTTPS. PHP 8.1+ with sessions, JSON and file access is required (locally tested on PHP 8.4; deployed on Hostinger with PHP 8.5). No Composer or database server is needed for this pilot.
2. Clone this repository or extract the repository ZIP locally. Use the deployment archive above, or manually upload **the contents of `public/`**, including hidden `.htaccess`, including its bundled `assets/THIRD_PARTY_LICENSES.txt`, into the domain's document root (often `public_html`). Do not upload the README or tests into the public document root.
3. Set `SCANLY_BASE_URL` or edit the canonical URL fallback in `config.php` to the final HTTPS URL (no trailing slash), e.g. `'https://yourdomain.ae'`. Do this before creating any dynamic QR codes. The QR code embeds this domain permanently. If hosting in a subdirectory include the subdirectory in `base_url`.
4. Set `storage` to an absolute private directory **outside all publicly served document roots**, writable by the PHP worker. The default is a sibling `scanly-private` directory of the document root (for example, alongside `public_html`, never inside it). On Hostinger, use a private directory under your account's home, not inside another site's public_html. The application creates it if permitted. Never make it world-writable. Keep it out of web-accessible paths even when using Nginx or when .htaccess is ignored.
5. Open your domain. Register a private pilot account. Create a dynamic QR, save it, download it and scan it on a real phone. Change its destination and check that the same QR redirects to the new destination. Verify analytics, pause/resume, HTTPS, account isolation, exports and mobile layout on your host.
6. Back up the private directory and configuration securely; losing `data.json` breaks all dynamic links. If migrating servers, preserve the same public domain and data.

## Run locally
From the extracted project folder:
```
php -S 127.0.0.1:8080 -t public
```
Open `http://127.0.0.1:8080/` in a browser. Local dynamic QR URLs will not work on a phone unless the server is reachable from it. Do not print local codes for public use.

## Data and security notes
This pilot uses a locked JSON store, atomic replacement and password hashes; the API includes CSRF checking, ownership validation, auth rate limiting and HTTP(S)-only dynamic destinations. Saved QR payloads and logos are stored in the private data file (not encrypted at rest); do not save confidential data or real Wi-Fi credentials in a shared pilot. Static QR codes can be downloaded without saving. Redirect counts include repeat requests and bots; they are not unique visitors. Device classification is approximate. Hosting access logs may contain IP addresses. The pilot has no admin moderation, domain verification or abuse-report workflow. Restrict access to trusted testers until these are in place. Do not put Basic Auth in front of public scan endpoints if external scans must work.

## Not included / required before commercial launch
- Stripe or other UAE gateway, recurring billing, VAT invoicing, subscription webhooks or plan enforcement. AED plan cards are proposals only.
- Arabic/RTL translation; the current UI is English. Unicode QR content is encoded as UTF-8, but device compatibility must be tested.
- Managed PDF/video/image storage or hosted landing pages, advanced vCard pages, customer custom domains, team permissions, geographic analytics, password-protected links, expiry scheduling, bulk creation and API keys.
- Email verification, password recovery, account/data deletion workflow, admin and abuse moderation, stronger rate limits, audit logs, security review, database migration (MySQL/PostgreSQL) and production load testing. The JSON store is appropriate only for a small pilot; it rewrites a shared file on every scan.
- UAE-specific legal/business compliance review and approved privacy/terms documents. The beta privacy page is informational only.

## Verification
PHP and JS syntax checks passed. Local HTTP API tests passed for registration, sign-in/logout, CSRF, account isolation, saving/updating a dynamic destination, stable QR ID, redirect counts, pause/resume and delete. The bundled QR encoder was run under Node and four rendered matrices were decoded by OpenCV (dynamic URL, WhatsApp URL, text and Wi-Fi). 

On 22 December 2026 the public Hostinger beta was also verified in a live browser: HTTPS homepage, guest static QR preview and enabled export controls, synthetic account registration, dynamic QR save, redirect to an initial destination, update to a second destination with the same QR link, two recorded redirects in the analytics dashboard, and test QR deletion. The test account was signed out. Actual export files, physical phone scanning, custom logo/pattern decoding, load capacity and other devices were not independently verified. The hosting file manager subsequently confirmed that `scanly-private` is outside `public_html` with directory permissions 700, and that the first Git deployment left only the application files in the document root. A synthetic test account remains because self-service account deletion is not yet implemented. See `tests/smoke.py` for the API/encoder test (requires Python requests, OpenCV, NumPy, PHP and Node).

## Third-party code
`public/assets/qr.js` bundles the QRCode JavaScript implementation by Kazuhiko Arase (MIT), sourced from the vendored implementation in qrcode-terminal. See `THIRD_PARTY_LICENSES.txt`.

## GitHub repository

The public source repository is [brandrootsdigital/scanly](https://github.com/brandrootsdigital/scanly). Clone it with:

```bash
git clone https://github.com/brandrootsdigital/scanly.git
cd scanly
```

This is a PHP backend application and cannot run as a complete site on GitHub Pages, which serves static content. Use GitHub for version control and deploy only the public source folder to PHP-compatible hosting as described above. A manual archive is also available via the build script.

The included GitHub Actions workflow runs PHP and JavaScript syntax checks and the API/QR smoke test on pushes and pull requests. Check the Actions tab for run results. Keep account data, production settings and credentials out of Git. See SECURITY.md.

### Local tests
```bash
python -m pip install -r tests/requirements.txt
python tests/smoke.py
```

### Licence

The first-party application is provided as the user's project; no public open-source licence has been selected. Third-party QR components retain the licences in THIRD_PARTY_LICENSES.txt.
