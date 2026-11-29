from unittest.mock import Mock
from urllib.error import HTTPError

import pytest

from scripts.poster_assets import fetch_title_logos


def test_title_logo_recovers_after_a_temporary_http_failure(monkeypatch):
    url = "https://example.test/logo.png"
    download = Mock(side_effect=[HTTPError(url, 503, "Unavailable", None, None), b"logo"])
    wait = Mock()
    monkeypatch.setattr(fetch_title_logos, "download_bytes", download)
    monkeypatch.setattr(fetch_title_logos, "sleep", wait)

    assert fetch_title_logos._download_title_logo(url) == b"logo"
    assert download.call_count == 2
    wait.assert_called_once_with(2)


@pytest.mark.parametrize(("status", "attempts"), [(404, 1), (503, 5)])
def test_title_logo_download_fails_after_a_permanent_error_or_retry_limit(
    monkeypatch, status, attempts,
):
    url = "https://example.test/logo.png"
    download = Mock(side_effect=HTTPError(url, status, "Failed", None, None))
    wait = Mock()
    monkeypatch.setattr(fetch_title_logos, "download_bytes", download)
    monkeypatch.setattr(fetch_title_logos, "sleep", wait)

    with pytest.raises(RuntimeError, match=f"HTTP Error {status}"):
        fetch_title_logos._download_title_logo(url)

    assert download.call_count == attempts
    assert wait.call_count == attempts - 1
