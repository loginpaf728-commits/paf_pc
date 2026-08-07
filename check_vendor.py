from models.vendor import VendorModel

vendor = VendorModel()

for row in vendor.all():

    print(dict(row))