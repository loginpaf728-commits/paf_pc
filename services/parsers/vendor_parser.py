import re


class VendorParser:

    @staticmethod
    def extract(text: str):

        match = re.search(r"PT\.\s+.+", text)

        return match.group().strip() if match else None