from models.vendor import VendorModel

vendor = VendorModel()

vendor.create(
    "V001",
    "PT GAYA MAKMUR MOBIL",
    "Jakarta Distribution Centre",
    "Endry",
    "08123456789"
)

print("Sukses")