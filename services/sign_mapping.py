import os
from models.approval import get_approval_by_name

SIGN_DIR = "output/sign"

# Mapping berdasarkan slot (person_1..4) + nama yang dipilih di dropdown
SIGN_MAP = {
    "person_1": {
        "PURBA DANARTA": "output/sign/purba.png",
        "PUSPA MARDATILA": "output/sign/puspa.png",
    },
    "person_2": {
        "FINANCE": "output/sign/finance.png",
    },
    "person_3": {
        "PUSPA MARDATILA": "output/sign/puspaa.png",
        "YUNI MASIANA": "output/sign/yuni.png",
    },
    "person_4": {
        "AGNESTY RIANITA": "output/sign/agnes.png",
        "JUSTIN YONG": "output/sign/justin.png",
    },
}


def get_sign_path(box: str, name: str) -> str | None:
    # 1. Cek mapping spesifik per box (misal puspa.png vs puspaa.png)
    mapped = SIGN_MAP.get(box, {}).get(name)
    if mapped and os.path.exists(mapped):
        return mapped

    # 2. Fallback: ambil nama file dari tabel approvals di database (folder output/sign)
    approval = get_approval_by_name(name)
    if approval and approval.get("sign"):
        filename = os.path.basename(approval["sign"])
        path = os.path.join(SIGN_DIR, filename)
        if os.path.exists(path):
            return path

    return None
