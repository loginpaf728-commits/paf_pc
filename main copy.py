from services.quotation_parser import QuotationParser
from services.generator import WordGenerator

parser = QuotationParser()

data = parser.parse("sample/pqh2601516.pdf")

generator = WordGenerator()

generator.generate(data)

print("Selesai generate Word")

def main():

    parser = QuotationParser()

    quotation = parser.parse("sample/pqh2601516.pdf")

    print(quotation)

if __name__ == "__main__":
    main()