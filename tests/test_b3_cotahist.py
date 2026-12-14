"""Tests for the COTAHIST downloader. No test touches the real network."""

from pathlib import Path

import pytest

from market_pipeline.ingest import b3_cotahist


class FakeResponse:
    def __init__(self, status_code: int, body: bytes = b"") -> None:
        self.status_code = status_code
        self._body = body

    def iter_content(self, chunk_size: int):
        yield self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        return False


def test_downloads_when_file_is_missing(tmp_path: Path, monkeypatch):
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        return FakeResponse(200, b"zip-bytes")

    monkeypatch.setattr(b3_cotahist.requests, "get", fake_get)

    result = b3_cotahist.download_cotahist(2024, tmp_path)

    assert result == tmp_path / "COTAHIST_A2024.ZIP"
    assert result.read_bytes() == b"zip-bytes"
    assert calls == [b3_cotahist.cotahist_url(2024)]
    assert not (tmp_path / "COTAHIST_A2024.ZIP.part").exists()


def test_skips_download_when_file_exists(tmp_path: Path, monkeypatch):
    existing = tmp_path / "COTAHIST_A2023.ZIP"
    existing.write_bytes(b"already here")

    def fail_get(url, **kwargs):
        raise AssertionError("should not request B3 when the file already exists")

    monkeypatch.setattr(b3_cotahist.requests, "get", fail_get)

    result = b3_cotahist.download_cotahist(2023, tmp_path)

    assert result == existing
    assert existing.read_bytes() == b"already here"


def test_second_run_does_not_download_again(tmp_path: Path, monkeypatch):
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        return FakeResponse(200, b"zip-bytes")

    monkeypatch.setattr(b3_cotahist.requests, "get", fake_get)

    b3_cotahist.download_cotahist(2022, tmp_path)
    b3_cotahist.download_cotahist(2022, tmp_path)

    assert len(calls) == 1


def test_raises_on_http_error_and_leaves_no_partial_file(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(
        b3_cotahist.requests, "get", lambda url, **kwargs: FakeResponse(404)
    )

    with pytest.raises(RuntimeError, match="HTTP 404"):
        b3_cotahist.download_cotahist(2010, tmp_path)

    assert not (tmp_path / "COTAHIST_A2010.ZIP").exists()
    assert not (tmp_path / "COTAHIST_A2010.ZIP.part").exists()
