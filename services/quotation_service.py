from database import get_db_connection


def save_quotation(data, pdf_path=None):

    conn = get_db_connection()
    cursor = conn.cursor()

    quotation_no = data.get("quotation_no")

    # cek apakah quotation sudah ada
    cursor.execute("""
        SELECT id 
        FROM quotations
        WHERE quotation_no = ?
    """, (quotation_no,))

    existing = cursor.fetchone()

    if existing:
        conn.close()
        return existing[0]


    # simpan header quotation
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
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("vendor"),
        quotation_no,
        data.get("date"),
        data.get("subtotal"),
        data.get("vat"),
        data.get("total"),
        pdf_path
    ))

    quotation_id = cursor.lastrowid


    # simpan item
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
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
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
    conn.close()

    return quotation_id