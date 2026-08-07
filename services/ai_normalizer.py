class AINormalizer:

    def normalize(self, data):

        items = []

        for index, item in enumerate(data.get("items", []), start=1):

            items.append({
                "no": index,

                "description": item.get(
                    "description",
                    ""
                ),

                "part_no": item.get(
                    "part_no",
                    item.get("code", "")
                ),

                "qty": item.get(
                    "qty",
                    item.get("quantity", 0)
                ),

                "unit": item.get(
                    "unit",
                    ""
                ),

                "price": item.get(
                    "price",
                    item.get("unit_price", 0)
                ),

                "discount": item.get(
                    "discount",
                    0
                ),

                "total": item.get(
                    "total",
                    0
                )
            })


        data["items"] = items

        return data