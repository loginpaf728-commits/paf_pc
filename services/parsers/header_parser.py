import re


class HeaderParser:

    @staticmethod
    def extract_quotation(text: str):

        patterns = [

            r"Quotation\s*No\s*:\s*([A-Z0-9\-]+)",

            r"Quotation\s*Number\s*:\s*([A-Z0-9\-]+)"

        ]

        for pattern in patterns:

            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                return match.group(1)

        return None


    @staticmethod
    def extract_date(text: str):

        patterns = [

            r"Date\s*:\s*(\d{2}/\d{2}/\d{4})",

            r"Quotation\s*Date\s*:\s*(\d{2}/\d{2}/\d{4})",

            r"Date\s*Requested\s*:\s*(\d{2}/\d{2}/\d{4})"

        ]

        for pattern in patterns:

            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                return match.group(1)

        return None