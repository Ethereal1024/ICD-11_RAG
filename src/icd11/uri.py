from enum import IntFlag
from urllib.parse import urlsplit


class Scope(IntFlag):
    FOUNDATION = 1
    MMS = 2


RELEASE = "2026-01"

FOUNDATION_ROOT = "icd/entity"
MMS_ROOT = f"/icd/release/11/{RELEASE}/mms"


def parse_uri(uri: str) -> tuple[str, Scope]:
    path = urlsplit(uri).path.rstrip("/")

    if path == FOUNDATION_ROOT:
        return "foundation", Scope.FOUNDATION

    if path == MMS_ROOT:
        return "mms", Scope.MMS

    if path.startswith(FOUNDATION_ROOT + "/"):
        key = path.removeprefix(FOUNDATION_ROOT + "/")
        return key, Scope.FOUNDATION

    if path.startswith(MMS_ROOT + "/"):
        key = path.removeprefix(MMS_ROOT + "/")
        return key, Scope.MMS

    raise ValueError(f"Unknown ICD URI: {uri}")
