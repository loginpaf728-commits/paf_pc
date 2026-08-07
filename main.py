from pprint import pprint

from services.generator import WordGenerator
from services.quotation_parser import QuotationParser


def main():

    parser = QuotationParser()

    data = parser.parse("sample/pqh2601516.pdf")

    pprint(data)

    generator = WordGenerator()

    generator.generate(data)

    print()
    print("✅ Word berhasil dibuat")
    print("output/hasil.docx")


if __name__ == "__main__":
    main()