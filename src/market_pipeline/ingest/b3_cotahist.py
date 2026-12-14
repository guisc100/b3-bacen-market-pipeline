"""Download B3 COTAHIST annual files.

The download is idempotent: if the file for the year already exists in the
destination folder, nothing is requested from B3 again.
"""

from __future__ import annotations

import logging
import os
from pathlib import Path

import requests

logger = logging.getLogger(__name__)

# NOT YET VALIDATED from a live network. Confirm this URL pattern on the B3
# historical quotes page before the first real run.
COTAHIST_URL_TEMPLATE = "https://bvmf.bmfbovespa.com.br/InstDocs/COTAHIST/COTAHIST_A{year}.ZIP"
REQUEST_TIMEOUT_SECONDS = 120
CHUNK_SIZE_BYTES = 1024 * 1024


def cotahist_url(year: int) -> str:
    """Return the public download URL for the COTAHIST file of a given year."""
    return COTAHIST_URL_TEMPLATE.format(year=year)


def download_cotahist(year: int, dest_dir: Path) -> Path:
    """Download the COTAHIST ZIP for `year` into `dest_dir`.

    Returns the path of the local file. Skips the download if the file already
    exists. Writes to a `.part` file first and renames it at the end, so an
    interrupted download never leaves a half-written file under the final name.
    """
    dest_dir.mkdir(parents=True, exist_ok=True)
    target = dest_dir / f"COTAHIST_A{year}.ZIP"

    if target.exists():
        logger.info("COTAHIST %s already present, skipping: %s", year, target)
        return target

    url = cotahist_url(year)
    partial = target.with_name(target.name + ".part")
    logger.info("Downloading COTAHIST %s from %s", year, url)

    try:
        with requests.get(url, stream=True, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            if response.status_code != 200:
                raise RuntimeError(
                    f"COTAHIST {year} download failed: HTTP {response.status_code} for {url}"
                )
            with open(partial, "wb") as fh:
                for chunk in response.iter_content(chunk_size=CHUNK_SIZE_BYTES):
                    fh.write(chunk)
        os.replace(partial, target)
    except BaseException:
        partial.unlink(missing_ok=True)
        raise

    logger.info("COTAHIST %s saved to %s (%d bytes)", year, target, target.stat().st_size)
    return target
