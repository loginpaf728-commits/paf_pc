from datetime import datetime


class JSONValidator:

    @staticmethod
    def validate(data):

        try:

            if data.get("date"):

                datetime.strptime(
                    data["date"],
                    "%d/%m/%Y"
                )

        except Exception:

            data["date"] = None

        return data