import os
from models.approval import get_approval_by_name, get_approval_by_slot_and_name

SIGN_DIRS = ["/tmp/sign", "output/sign"] if os.environ.get("VERCEL") else ["output/sign"]

# Fallback mapping bawaan jika approver belum memakai code_approval person_1..4 di DB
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


def _find_sign_file(sign_value: str) -> str | None:
    if not sign_value:
        return None
    filename = os.path.basename(sign_value)
    for sign_dir in SIGN_DIRS:
        path = os.path.join(sign_dir, filename)
        if os.path.exists(path):
            return path
    return None


def get_sign_path(box: str, name: str) -> str | None:
    # 1. Prioritaskan data dari tabel approvals berdasarkan posisi (person_1..4) + nama
    approval = get_approval_by_slot_and_name(box, name)
    if approval:
        path = _find_sign_file(approval.get("sign"))
        if path:
            return path

    # 2. Fallback: cek mapping bawaan spesifik per box (misal puspa.png vs puspaa.png)
    mapped = SIGN_MAP.get(box, {}).get(name)
    if mapped and os.path.exists(mapped):
        return mapped

    # 3. Fallback terakhir: cari berdasarkan nama saja di DB (untuk data lama code_approval 1..6)
    approval = get_approval_by_name(name)
    if approval:
        return _find_sign_file(approval.get("sign"))

    return None
