"""Safely acquire and extract only the official C-MAPSS FD001 source files."""

from __future__ import annotations

import hashlib
import io
import json
import os
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DESTINATION = PROJECT_ROOT / "data" / "raw" / "CMAPSS"
ARCHIVE_NAME = "CMAPSSData.zip"
ARCHIVE_URL = (
    "https://phm-datasets.s3.amazonaws.com/NASA/"
    "6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip"
)
OUTER_MEMBER = "6. Turbofan Engine Degradation Simulation Data Set/CMAPSSData.zip"
REQUIRED_MEMBERS = ["train_FD001.txt", "test_FD001.txt", "RUL_FD001.txt"]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def download_archive(archive_path: Path) -> None:
    if archive_path.exists():
        return
    temporary_path = archive_path.with_suffix(archive_path.suffix + ".part")
    if temporary_path.exists():
        raise FileExistsError(f"Refusing to overwrite partial download: {temporary_path}")
    request = urllib.request.Request(ARCHIVE_URL, headers={"User-Agent": "VANGUARD-research/0.1"})
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            if response.status != 200:
                raise RuntimeError(f"NASA archive request returned HTTP {response.status}")
            with temporary_path.open("xb") as destination:
                while chunk := response.read(1024 * 1024):
                    destination.write(chunk)
        if archive_path.exists():
            raise FileExistsError(f"Refusing to overwrite existing archive: {archive_path}")
        os.rename(temporary_path, archive_path)
    except Exception:
        if temporary_path.exists():
            temporary_path.unlink()
        raise


def main() -> None:
    DESTINATION.mkdir(parents=True, exist_ok=True)
    archive_path = DESTINATION / ARCHIVE_NAME
    download_archive(archive_path)

    archive_bytes = archive_path.read_bytes()
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as outer:
        if outer.testzip() is not None:
            raise ValueError("The downloaded outer ZIP failed CRC validation")
        if OUTER_MEMBER not in outer.namelist():
            raise ValueError(f"Expected inner archive not found: {OUTER_MEMBER}")
        inner_bytes = outer.read(OUTER_MEMBER)
    with zipfile.ZipFile(io.BytesIO(inner_bytes)) as inner:
        if inner.testzip() is not None:
            raise ValueError("The inner NASA ZIP failed CRC validation")
        missing = [name for name in REQUIRED_MEMBERS if name not in inner.namelist()]
        if missing:
            raise ValueError(f"Required FD001 files missing from archive: {missing}")
        payloads = {name: inner.read(name) for name in REQUIRED_MEMBERS}
        readme = inner.read("readme.txt") if "readme.txt" in inner.namelist() else b""

    for name, content in payloads.items():
        destination = DESTINATION / name
        if destination.exists():
            if destination.read_bytes() != content:
                raise FileExistsError(f"Refusing to overwrite differing raw file: {destination}")
            continue
        destination.write_bytes(content)

    readme_path = DESTINATION / "NASA_readme.txt"
    if readme and not readme_path.exists():
        readme_path.write_bytes(readme)

    manifest = {
        "dataset": "NASA C-MAPSS Turbofan Engine Degradation Simulation Data Set",
        "subset": "FD001",
        "source_url": ARCHIVE_URL,
        "source_repository": "NASA Prognostics Center of Excellence Data Set Repository",
        "archive": ARCHIVE_NAME,
        "archive_size_bytes": len(archive_bytes),
        "archive_sha256": sha256(archive_bytes),
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "files": {
            name: {"size_bytes": len(payload), "sha256": sha256(payload)}
            for name, payload in payloads.items()
        },
        "license_note": "NASA Open Data Portal metadata does not specify a license; verify terms before redistribution.",
    }
    manifest_path = DESTINATION / "manifest.json"
    if manifest_path.exists():
        existing = json.loads(manifest_path.read_text(encoding="utf-8"))
        if existing.get("archive_sha256") != manifest["archive_sha256"]:
            raise FileExistsError(f"Refusing to overwrite differing manifest: {manifest_path}")
        manifest = existing
    else:
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    print(f"Validated NASA archive: {archive_path} ({len(archive_bytes)} bytes)")
    print(f"Archive SHA-256: {manifest['archive_sha256']}")
    for name, details in manifest["files"].items():
        print(f"{name}: {details['size_bytes']} bytes; SHA-256 {details['sha256']}")


if __name__ == "__main__":
    main()
