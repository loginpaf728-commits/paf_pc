import re


class ItemParser:

    @staticmethod
    def clean_money(value):
        if not value:
            return 0.0
        value = value.replace(",", "").strip()
        try:
            return float(value)
        except ValueError:
            return 0.0

    # Pisahkan header (no, description, qty, unit) dari blok angka di akhir
    HEADER_PATTERN = re.compile(
        r"^(\d+)\s+"                     # no
        r"(.+?)\s+"                      # description (non-greedy)
        r"(\d+(?:[.,]\d+)?)\s+"          # qty
        r"([A-Za-z]+)\s+"                # unit
        r"(.+)$"                         # sisa: blok angka (price, discount, total, dst) - bisa nempel
    )

    # Angka uang: 1.234,56 atau 1,234.56 atau 0.00 dst
    NUMBER_PATTERN = re.compile(r"\d{1,3}(?:,\d{3})*\.\d{2}")

    @classmethod
    def extract(cls, text):
        items = []
        lines = text.split("\n")

        for line in lines:
            line = line.strip()

            if not line or not re.match(r"^\d+\s", line):
                continue

            match = cls.HEADER_PATTERN.match(line)

            if not match:
                print(f"Skip line (format tidak cocok): {line!r}")
                continue

            no, description, qty, unit, tail = match.groups()

            numbers = cls.NUMBER_PATTERN.findall(tail)

            if len(numbers) < 2:
                print(f"Skip line (angka tidak lengkap): {line!r}")
                continue

            price = numbers[0]
            total = numbers[-1]

            items.append({
                "no": int(no),
                "part_no": "",
                "description": description.strip(),
                "qty": float(qty.replace(",", ".")),
                "unit": unit,
                "price": cls.clean_money(price),
                "total": cls.clean_money(total)
            })

        return items