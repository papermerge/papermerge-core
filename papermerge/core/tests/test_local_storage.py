from io import BytesIO

import pytest
from fastapi import UploadFile

from papermerge.core.config import get_settings
from papermerge.storage.backends.local import LocalBackend
from papermerge.storage.exc import StorageUploadError


async def upload(object_key: str):
    return await LocalBackend().upload_file(
        file=UploadFile(BytesIO(b"content")),
        object_key=object_key,
        content_type="application/pdf",
        max_file_size=100,
    )


async def test_upload_file_inside_media_root(tmp_path, monkeypatch):
    monkeypatch.setattr(get_settings(), "media_root", tmp_path / "media")

    await upload("docvers/invoice.pdf")

    saved = tmp_path / "media" / "docvers" / "invoice.pdf"
    assert saved.read_bytes() == b"content"


@pytest.mark.parametrize("object_key", ["../escaped.pdf", "a/../../escaped.pdf"])
async def test_upload_file_outside_media_root(object_key, tmp_path, monkeypatch):
    monkeypatch.setattr(get_settings(), "media_root", tmp_path / "media")

    with pytest.raises(StorageUploadError):
        await upload(object_key)

    assert not (tmp_path / "escaped.pdf").exists()
