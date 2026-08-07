import sqlite3

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # PASTIKAN HANYA ADA 5 KOLOM DI SINI
    cursor.execute('''CREATE TABLE IF NOT EXISTS vendors 
                      (code TEXT PRIMARY KEY, name TEXT, address TEXT, pic TEXT, phone TEXT)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS departments 
                      (code TEXT PRIMARY KEY, name TEXT)''')
    
    # Di dalam fungsi init_db()
    # Di dalam fungsi init_db()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sub_departments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            department_code TEXT,
            code TEXT,
            name TEXT,
            pic TEXT,
            phone TEXT,
            company_name TEXT,
            company_address TEXT,
            FOREIGN KEY (department_code) REFERENCES departments(code)
        )
    """)
        
    # Di database.py
    cursor.execute('''CREATE TABLE IF NOT EXISTS company_addresses 
                  (code TEXT PRIMARY KEY, name TEXT, address TEXT)''') # Ubah 'company' jadi 'name'
    
    # Di dalam init_db() pada database.py
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS approvals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    approver_name TEXT,
                    code_approval TEXT,
                    sign TEXT
                )
            ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS approval_flows (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code_approval TEXT,
            box_order INTEGER,
            box_name TEXT
        )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS approval_flow_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        flow_id INTEGER,
        approval_id INTEGER,
        signer_order INTEGER,
        FOREIGN KEY(flow_id) REFERENCES approval_flows(id),
        FOREIGN KEY(approval_id) REFERENCES approvals(id)
    )
''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS quotations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    vendor TEXT,
                    quotation_no TEXT UNIQUE,
                    quotation_date TEXT,
                    subtotal REAL,
                    vat REAL,
                    total REAL,
                    pdf_path TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )''')
                

    cursor.execute('''CREATE TABLE IF NOT EXISTS quotation_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    quotation_id INTEGER,
                    code TEXT,
                    part_no TEXT,
                    description TEXT,
                    quantity REAL,
                    unit TEXT,
                    unit_price REAL,
                    discount REAL,
                    total REAL,
                    FOREIGN KEY(quotation_id) REFERENCES quotations(id)
                )''')
    
    conn.commit()
    conn.close()
    print("✅ Database & Tabel berhasil diinisialisasi!")