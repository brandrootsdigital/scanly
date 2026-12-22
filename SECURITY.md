# Security and private pilot

Scanly is a small pilot prototype with a public beta URL, not an audited or production-ready subscription service. Run it with HTTPS and configure private storage outside every public web root. Before admitting customers, independently verify private storage permissions and access restrictions.

- Do not commit runtime data, customer account records, QR destinations, logs, API keys, passwords, or production configuration.
- Set SCANLY_BASE_URL and SCANLY_STORAGE on the server, and keep backups outside the repository and every web root. Deploy only the public files via build-hostinger.py; never upload the whole repository or leave deployment ZIPs web-accessible.
- Keep registration restricted to trusted testers until account verification, abuse moderation, stronger rate limiting, data deletion and production storage are implemented.
- Report suspected vulnerabilities privately to the repository owner. Never include real customer data or credentials in a public issue.
