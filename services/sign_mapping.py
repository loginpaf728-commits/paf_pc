import os

# Mapping berdasarkan slot (person_1..4) + nama yang dipilih di dropdown
SIGN_MAP = {
    "person_1": {
        "PURBA DANARTA": "output/sign_copy/purba.png",
        "PUSPA MARDATILA": "output/sign_copy/puspa.png",
    },
    "person_2": {
        "FINANCE": "output/sign_copy/finance.png",
    },
    "person_3": {
        "PUSPA MARDATILA": "output/sign_copy/puspaa.png",
        "YUNI MASIANA": "output/sign_copy/yuni.png",
    },
    "person_4": {
        "AGNESTY RIANITA": "output/sign_copy/agnes.png",
        "JUSTIN YONG": "output/sign_copy/justin.png",
    },
}

def get_sign_path(box: str, name: str) -> str | None:
    path = SIGN_MAP.get(box, {}).get(name)
    if path and os.path.exists(path):
        return path
    return None