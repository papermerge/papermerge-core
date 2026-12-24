import uuid
from pathlib import Path

import pytest

from papermerge.core.types import ImagePreviewSize
from papermerge.core import constants as const
from papermerge.core import pathlib as plib


def test_thumbnail_path_1():
    uid = uuid.uuid4()
    str_uuid = str(uid)
    actual = plib.thumbnail_path(uid)

    expected = Path(
        const.THUMBNAILS,
        const.JPG,
        str_uuid[0:2],
        str_uuid[2:4],
        str_uuid,
        f"{ImagePreviewSize.sm.value}.{const.JPG}",
    )

    assert actual == expected


def test_page_preview_jpg_path():
    uid = uuid.uuid4()
    str_uuid = str(uid)

    actual = plib.page_preview_jpg_path(uid, ImagePreviewSize.md)
    expected = Path(
        const.PREVIEWS,
        const.PAGES,
        str_uuid[0:2],
        str_uuid[2:4],
        str_uuid,
        f"{ImagePreviewSize.md.value}.{const.JPG}",
    )

    assert actual == expected


@pytest.mark.parametrize(
    "file_name, expected",
    [
        ("invoice.pdf", "invoice.pdf"),
        ("my invoice..final.pdf", "my invoice..final.pdf"),
        ("../../../etc/invoice.pdf", "invoice.pdf"),
        ("/etc/invoice.pdf", "invoice.pdf"),
        ("..\\..\\invoice.pdf", "invoice.pdf"),
        ("C:\\scans\\invoice.pdf", "invoice.pdf"),
    ],
)
def test_safe_file_name(file_name, expected):
    assert plib.safe_file_name(file_name) == expected


@pytest.mark.parametrize(
    "file_name", ["", ".", "..", "/", "scans/", "../..", "a\0.pdf"]
)
def test_safe_file_name_rejects_unusable_names(file_name):
    with pytest.raises(ValueError):
        plib.safe_file_name(file_name)
