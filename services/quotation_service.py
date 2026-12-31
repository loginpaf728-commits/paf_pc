from database import get_db_connection


def save_quotation(data, pdf_path=None):
    conn = get_db_connection()
    cursor = conn.cursor()

    quotation_no = data.get("quotation_no")

    # Cek apakah quotation sudah ada
    cursor.execute("""
        SELECT id
        FROM quotations
        WHERE quotation_no = %s
    """, (quotation_no,))

    existing = cursor.fetchone()

    if existing:
        quotation_id = existing["id"]
        cursor.close()
        conn.close()
        return quotation_id

    # Simpan header quotation & ambil ID yang baru dibuat
    cursor.execute("""
        INSERT INTO quotations (
            vendor,
            quotation_no,
            quotation_date,
            subtotal,
            vat,
            total,
            pdf_path
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id
    """, (
        data.get("vendor"),
        quotation_no,
        data.get("date"),
        data.get("subtotal"),
        data.get("vat"),
        data.get("total"),
        pdf_path
    ))

    quotation_id = cursor.fetchone()["id"]

    # Simpan item
    for item in data.get("items", []):
        cursor.execute("""
            INSERT INTO quotation_items (
                quotation_id,
                code,
                part_no,
                description,
                quantity,
                unit,
                unit_price,
                discount,
                total
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            quotation_id,
            item.get("code", ""),
            item.get("part_no", ""),
            item.get("description"),
            item.get("qty"),
            item.get("unit"),
            item.get("price"),
            item.get("discount", 0),
            item.get("total")
        ))

    conn.commit()
    cursor.close()
    conn.close()

    return quotation_id
