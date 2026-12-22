#!/usr/bin/env python3
"""Build a Hostinger-ready ZIP; includes only explicitly approved public files."""

import argparse
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
PUBLIC_FILES = (
    ".htaccess",
    "index.php",
    "config.php",
    "assets/app.js",
    "assets/qr.js",
    "assets/style.css",
)


def canonical_url(value: str) -> str:
    """Require a canonical HTTPS base URL, optionally with a subdirectory."""
    value = value.rstrip("/")
    try:
        url = urlsplit(value)
        if (
            url.scheme != "https"
            or not url.hostname
            or url.username is not None
            or url.password is not None
            or url.query
            or url.fragment
            or any(c.isspace() or c in "'\\\"<>" for c in value)
        ):
            raise ValueError
        _ = url.port
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use an HTTPS URL without credentials, query or fragment.") from exc
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", required=True, type=canonical_url)
    parser.add_argument("--output", type=Path, default=Path("scanly-hostinger-deploy.zip"))
    args = parser.parse_args()
    output = args.output.resolve()
    public = ROOT / "public"
    if output == public or public in output.parents:
        parser.error("Keep the deployment archive outside the public source directory.")
    if output.suffix.lower() != ".zip":
        parser.error("The output must have a .zip extension.")
    config = (public / "config.php").read_text(encoding="utf-8")
    placeholder = "getenv('SCANLY_BASE_URL') ?: ''"
    if config.count(placeholder) != 1:
        parser.error("Expected the portable configuration template; do not package a customised config.")
    config = config.replace(placeholder, f"getenv('SCANLY_BASE_URL') ?: '{args.base_url}'")
    # Explicit file list intentionally excludes .git, test files, private storage,
    # credentials, and other repository files.
    for relative in PUBLIC_FILES:
        if not (public / relative).is_file():
            parser.error(f"Missing public file: {relative}")
    if output.exists():
        parser.error(f"Output already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for relative in PUBLIC_FILES:
            if relative == "config.php":
                archive.writestr(relative, config)
            else:
                archive.write(public / relative, relative)
        archive.write(ROOT / "THIRD_PARTY_LICENSES.txt", "assets/THIRD_PARTY_LICENSES.txt")
    print(f"Created {output}; upload and extract its contents into the document root.")


if __name__ == "__main__":
    main()
