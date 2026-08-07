class AINormalizer:

    def normalize(self, data):

        normalized_items = []

        for index, item in enumerate(data.get("items", []), start=1):

            normalized_items.append({

                "no": index,

                "description": item.get(
                    "description",
                    ""
                ),

                "part_no": item.get(
                    "part_no",
                    item.get("stock_code", "")
                ),

                "qty": item.get(
                    "quantity",
                    item.get("qty", 0)
                ),

                "unit": item.get(
                    "unit",
                    ""
                ),

                "price": item.get(
                    "unit_price",
                    item.get("price", 0)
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


        data["items"] = normalized_items

        return data