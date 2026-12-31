-- ============================================================================
-- Migrasi Schema & Data dari SQLite (database.db) ke Supabase (PostgreSQL)
-- Cara pakai: Copy-paste seluruh isi file ini ke Supabase Dashboard > SQL Editor > Run
-- ============================================================================

CREATE TABLE IF NOT EXISTS vendors (
    code TEXT PRIMARY KEY,
    name TEXT,
    address TEXT,
    pic TEXT,
    phone TEXT
);

CREATE TABLE IF NOT EXISTS departments (
    code TEXT PRIMARY KEY,
    name TEXT
);

CREATE TABLE IF NOT EXISTS sub_departments (
    id SERIAL PRIMARY KEY,
    department_code TEXT REFERENCES departments(code),
    code TEXT,
    name TEXT,
    pic TEXT,
    phone TEXT,
    company_name TEXT,
    company_address TEXT
);

CREATE TABLE IF NOT EXISTS company_addresses (
    code TEXT PRIMARY KEY,
    name TEXT,
    address TEXT
);

CREATE TABLE IF NOT EXISTS approvals (
    id SERIAL PRIMARY KEY,
    approver_name TEXT,
    code_approval TEXT,
    sign TEXT
);

CREATE TABLE IF NOT EXISTS approval_flows (
    id SERIAL PRIMARY KEY,
    code_approval TEXT,
    box_order INTEGER,
    box_name TEXT
);

CREATE TABLE IF NOT EXISTS approval_flow_detail (
    id SERIAL PRIMARY KEY,
    flow_id INTEGER REFERENCES approval_flows(id),
    approval_id INTEGER REFERENCES approvals(id),
    signer_order INTEGER
);

CREATE TABLE IF NOT EXISTS quotations (
    id SERIAL PRIMARY KEY,
    vendor TEXT,
    quotation_no TEXT UNIQUE,
    quotation_date TEXT,
    subtotal DOUBLE PRECISION,
    vat DOUBLE PRECISION,
    total DOUBLE PRECISION,
    pdf_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS quotation_items (
    id SERIAL PRIMARY KEY,
    quotation_id INTEGER REFERENCES quotations(id),
    code TEXT,
    part_no TEXT,
    description TEXT,
    quantity DOUBLE PRECISION,
    unit TEXT,
    unit_price DOUBLE PRECISION,
    discount DOUBLE PRECISION,
    total DOUBLE PRECISION
);

-- Data untuk tabel: vendors (17 baris)
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('V1', 'PT. Gaya Makmur Mobil', 'Jakarta Distribution Centre Blok F1 No.8 Pluit-Penjaringan, Jakarta Utara - DKI Jakarta', 'Sofyan', '0896-1444-0113') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v2', 'CV. Jaya Indo Perkasa', 'JL.Taman Sari Raya Gedung Asem Reges Blok AKS No.98', 'Devi', '0853-2536-2624') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v3', 'PT. Hartono Raya Motor', 'Jl. Daan Mogot No.99 N 1, RT.6/RW.5, Duri Kepa, Kec. Kb. Jeruk, Kota Jakarta Barat, Daerah Khusus Ibukota Jakarta 11510', 'Kurniawan', '0813-1614-7385') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v4', 'PT. Yonming Marketing Indonesia', 'Komplek Pergudangan Centra Cakung, JL Cakung Cilincing Timur KM.3. Blok J1 NO.12 & 15 Jakarta Utara, Jakarta 14140 ', 'Agung', '0811-1051-6897') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v5', 'PT. Paderona Arthajaya', 'Komplek Pergudangan Kosambi Permai, Jl. Raya Perancis No.20 Blk L, Jatimulya, Kec. Kosambi, Kabupaten Tangerang, Banten 15211', 'Shintya', '0812-8364-2447') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v6', 'PT. Enerflex', 'Kawasan Central Cakung Blok K 16-18, Jl. Raya Cakung - Cilingcing Km. 3 Jakarta Utara, Jakarta 14140', 'Taufik', '0811-1927-7273') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v7', 'CV. Amanah Fire Safetyindo', 'Gg. Mandiri, Susukan, Kecamatan Bojonggede, Kabupaten Bogor, Jawa Barat 16920', 'Heru', '0858-8245-0642') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v8', 'Aneka Panel Electric', 'Plaza Kenari Mas Lantai 5 Blok MC No. 9-10, Jln Kramat Raya No. 101, Kec. Senen, Jakarta Pusat 10440', 'Hendra', '0817-800-856') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v9', 'PT. Inovasi Technology Engineering', 'Jl. Elang Raya Jayasampurna RT 043 Rw 016 Serang Baru, Bekasi 17330', 'Hartoyo', '0821-7000-4463') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v10', 'CV. BJE Engineering', 'Ruko Gardenia Jl. Cikarang Baru Raya No. 08 Sertajaya, Kec. Cikarang Timur', 'Bambang', '0812-2919-736') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v11', 'PT. Solusi Bangun Beton', 'Talavera Suite 15th floor, Talavera Office Park, JL TB Simatupang No. 22-26, Jakarta 12430', 'Carolus', '0811-1109-972') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v12', 'Gema Anugrah Electric', 'Plaza Kenari Mas Lt. LG Blok B No. 182 Jl. Kramat Raya No. 101 Jakarta Pusat', 'Ida Ravila', '0813-9846-4019') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v13', 'PT. Takumi Raya Indotech', 'Ruko Cikarang Central CitY Blok H No 26 Kelurahan Ciantra, Cikarang Selatan - Bekasi 17852', 'Ade Hidayat', '0852-1516-1560') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v14', 'PT. Dame Alam Sejahtera', 'Jl. Raya Proklamasi Kaceot II RT.001/012 Kel. Tunggak Jati Kec. Karawang Barat - Karawang', 'Arta Silalahi', '0811-9544-554') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v15', 'Ika Purnamasari', 'Perumahan Bumi Sejahtera Cikarang Gang Sayang No 22 Sukadami Cikarang Selatan', 'Intan Permata', '0856-6953-2622') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v16', 'PT. Syslab', 'Sentul City Plaza Amsterdam, Jl. MH. Thamrin Blok D2-D6, Citaringgul, Kec. Babakan Madang, Kabupaten Bogor, Jawa Barat 16810', 'Ardy', '0857-1486-9511') ON CONFLICT (code) DO NOTHING;
INSERT INTO vendors (code, name, address, pic, phone) VALUES ('v17', 'PT. Sejahtera Visitama', 'Jl Star of Asia Drive No. 92 Curug, Kab. Tangerang Banten, 15814', 'Viriana', '0878-0945-4619') ON CONFLICT (code) DO NOTHING;

-- Data untuk tabel: departments (7 baris)
INSERT INTO departments (code, name) VALUES ('QHSE', 'QHSE') ON CONFLICT (code) DO NOTHING;
INSERT INTO departments (code, name) VALUES ('FAD', 'FAD') ON CONFLICT (code) DO NOTHING;
INSERT INTO departments (code, name) VALUES ('SBD', 'SBD') ON CONFLICT (code) DO NOTHING;
INSERT INTO departments (code, name) VALUES ('OM', 'OM') ON CONFLICT (code) DO NOTHING;
INSERT INTO departments (code, name) VALUES ('HRD', 'HRD') ON CONFLICT (code) DO NOTHING;
INSERT INTO departments (code, name) VALUES ('SCOD', 'SCOD') ON CONFLICT (code) DO NOTHING;
INSERT INTO departments (code, name) VALUES ('OPD', 'OPD') ON CONFLICT (code) DO NOTHING;

-- Data untuk tabel: sub_departments (11 baris)
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (10, 'OPD', 'PLANT', 'PLANT', 'Topan', '0812-3211-3727', 'PT. Dgas Alam Semesta', 'Jl. Sadewa No.218, Wangunharja, Cikarang Utara, Bekasi, Jawa Barat 17530') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (18, 'OPD', 'FLEET', 'FLEET', 'Wahid', '0852-1580-5386', 'PT. Dgas Alam Semesta', 'Jl. Sadewa No.218, Wangunharja, Cikarang Utara, Bekasi, Jawa Barat 17530') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (19, 'SCOD', 'INV', 'INV', 'Henik', '0878-3640-9060', 'PT. Dgas Alam Semesta', 'Jl. Sadewa No.218, Wangunharja, Cikarang Utara, Bekasi, Jawa Barat 17530') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (20, 'SCOD', 'ADM', 'ADM', 'Jesica', '0896-6421-0087', 'PT. Dgas Alam Semesta', 'Cibis Nine, Level 12, Unit N-2, Jl. TB Simatupang No.2, RT.13/RW.5, Cilandak Timur, Pasar Minggu, Kota Jakarta Sleatan, Jakarta 12560') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (21, 'SCOD', 'IT', 'IT', 'Ozi', '0822-5824-3725', 'PT. Dgas Alam Semesta', 'Cibis Nine, Level 12, Unit N-2, Jl. TB Simatupang No.2, RT.13/RW.5, Cilandak Timur, Pasar Minggu, Kota Jakarta Sleatan, Jakarta 12560') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (22, 'HRD', 'HR', 'HR', 'Tria', '0812-9712-8783', 'PT. Dgas Alam Semesta', 'Cibis Nine, Level 12, Unit N-2, Jl. TB Simatupang No.2, RT.13/RW.5, Cilandak Timur, Pasar Minggu, Kota Jakarta Sleatan, Jakarta 12560') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (23, 'QHSE', 'HSE', 'HSE', 'Amri', '0821-2360-3434', 'PT. Dgas Alam Semesta', 'Jl. Sadewa No.218, Wangunharja, Cikarang Utara, Bekasi, Jawa Barat 17530') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (24, 'FAD', 'FAD', 'FAD', 'Vivi', '0821-2321-8213', 'PT. Dgas Alam Semesta', 'Cibis Nine, Level 12, Unit N-2, Jl. TB Simatupang No.2, RT.13/RW.5, Cilandak Timur, Pasar Minggu, Kota Jakarta Sleatan, Jakarta 12560') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (25, 'SBD', 'SALES', 'SALES', 'Rizky', '0823-7832-4142', 'PT. Dgas Alam Semesta', 'Cibis Nine, Level 12, Unit N-2, Jl. TB Simatupang No.2, RT.13/RW.5, Cilandak Timur, Pasar Minggu, Kota Jakarta Sleatan, Jakarta 12560') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (26, 'OM', 'MT', 'MT', 'Bima', '0821-4088-3550', 'PT. Dgas Alam Semesta', 'Cibis Nine, Level 12, Unit N-2, Jl. TB Simatupang No.2, RT.13/RW.5, Cilandak Timur, Pasar Minggu, Kota Jakarta Sleatan, Jakarta 12560') ON CONFLICT (id) DO NOTHING;
INSERT INTO sub_departments (id, department_code, code, name, pic, phone, company_name, company_address) VALUES (27, 'OM', 'LEGAL', 'LEGAL', 'Ary', '0811-980-555', 'PT. Dgas Alam Semesta', 'Cibis Nine, Level 12, Unit N-2, Jl. TB Simatupang No.2, RT.13/RW.5, Cilandak Timur, Pasar Minggu, Kota Jakarta Sleatan, Jakarta 12560') ON CONFLICT (id) DO NOTHING;

-- Data untuk tabel: company_addresses (3 baris)
INSERT INTO company_addresses (code, name, address) VALUES ('sub-operation', 'PT Dgas Alam Semesta', 'Jl. Sadewa No.218, Wangunharja, Kec. Cikarang Utara, Kabupaten Bekasi, Jawa Barat 17530') ON CONFLICT (code) DO NOTHING;
INSERT INTO company_addresses (code, name, address) VALUES ('sub-operation-2', 'PT Dgas Alam Semesta', 'PT Dgas Alam SemestaJl. Sadewa No.218, Wangunharja, Kec. Cikarang Utara, Kabupaten Bekasi, Jawa Barat 17530	') ON CONFLICT (code) DO NOTHING;
INSERT INTO company_addresses (code, name, address) VALUES ('supply chain', 'PT Dgas Alam Semesta', 'cikarang') ON CONFLICT (code) DO NOTHING;

-- Data untuk tabel: approvals (6 baris)
INSERT INTO approvals (id, approver_name, code_approval, sign) VALUES (8, 'YUNI MASIANA', '4', 'yuni.png') ON CONFLICT (id) DO NOTHING;
INSERT INTO approvals (id, approver_name, code_approval, sign) VALUES (9, 'AGNESTY RIANITA', '5', 'agnes.png') ON CONFLICT (id) DO NOTHING;
INSERT INTO approvals (id, approver_name, code_approval, sign) VALUES (10, 'JUSTIN YONG', '6', 'justin.png') ON CONFLICT (id) DO NOTHING;
INSERT INTO approvals (id, approver_name, code_approval, sign) VALUES (11, 'PURBA DANARTA', '1', 'purba.png') ON CONFLICT (id) DO NOTHING;
INSERT INTO approvals (id, approver_name, code_approval, sign) VALUES (12, 'PUSPA MARDATILA', '2', 'puspa.png') ON CONFLICT (id) DO NOTHING;
INSERT INTO approvals (id, approver_name, code_approval, sign) VALUES (13, 'FINANCE', '3', 'finance.png') ON CONFLICT (id) DO NOTHING;

-- Data untuk tabel: approval_flows (4 baris)
INSERT INTO approval_flows (id, code_approval, box_order, box_name) VALUES (1, 'Code Approval', 1, 'person_1') ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flows (id, code_approval, box_order, box_name) VALUES (2, 'Code Approval', 2, 'person_2') ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flows (id, code_approval, box_order, box_name) VALUES (3, 'Code Approval', 3, 'person_3') ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flows (id, code_approval, box_order, box_name) VALUES (4, 'Code Approval', 4, 'person_4') ON CONFLICT (id) DO NOTHING;

-- Data untuk tabel: approval_flow_detail (7 baris)
INSERT INTO approval_flow_detail (id, flow_id, approval_id, signer_order) VALUES (15, 1, 11, 1) ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flow_detail (id, flow_id, approval_id, signer_order) VALUES (16, 1, 12, 2) ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flow_detail (id, flow_id, approval_id, signer_order) VALUES (17, 2, 13, 1) ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flow_detail (id, flow_id, approval_id, signer_order) VALUES (18, 3, 12, 1) ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flow_detail (id, flow_id, approval_id, signer_order) VALUES (19, 3, 8, 2) ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flow_detail (id, flow_id, approval_id, signer_order) VALUES (20, 4, 9, 1) ON CONFLICT (id) DO NOTHING;
INSERT INTO approval_flow_detail (id, flow_id, approval_id, signer_order) VALUES (21, 4, 10, 2) ON CONFLICT (id) DO NOTHING;

-- Data untuk tabel: quotations (2 baris)
INSERT INTO quotations (id, vendor, quotation_no, quotation_date, subtotal, vat, total, pdf_path, created_at) VALUES (1, 'PT YONMING MARKETING INDONESIA', 'IDJKTQUO2606-18732', NULL, 2500000.0, 275000.0, 2775000.0, NULL, '2026-07-15 11:17:25') ON CONFLICT (id) DO NOTHING;
INSERT INTO quotations (id, vendor, quotation_no, quotation_date, subtotal, vat, total, pdf_path, created_at) VALUES (2, 'PT Vendor 1
Jakarta', '', '2026-07-15', 2564102.564102564, 282051.28205128206, 2846153.846153846, NULL, '2026-07-15 12:53:39') ON CONFLICT (id) DO NOTHING;

-- Data untuk tabel: quotation_items (2 baris)
INSERT INTO quotation_items (id, quotation_id, code, part_no, description, quantity, unit, unit_price, discount, total) VALUES (1, 1, 'LABOUR CHARGE', NULL, 'JASA GENERAL CHECKING', 1.0, 'UNIT', 2500000.0, 0.0, 2500000.0) ON CONFLICT (id) DO NOTHING;
INSERT INTO quotation_items (id, quotation_id, code, part_no, description, quantity, unit, unit_price, discount, total) VALUES (2, 2, '', '', 'JASA GENERAL CHECKING', 1.0, 'UNIT', 2564103.0, 0.0, 2564103.0) ON CONFLICT (id) DO NOTHING;

-- Reset sequence SERIAL agar auto-increment lanjut dari ID terakhir
SELECT setval(pg_get_serial_sequence('sub_departments', 'id'), COALESCE((SELECT MAX(id) FROM sub_departments), 1), (SELECT COUNT(*) > 0 FROM sub_departments));
SELECT setval(pg_get_serial_sequence('approvals', 'id'), COALESCE((SELECT MAX(id) FROM approvals), 1), (SELECT COUNT(*) > 0 FROM approvals));
SELECT setval(pg_get_serial_sequence('approval_flows', 'id'), COALESCE((SELECT MAX(id) FROM approval_flows), 1), (SELECT COUNT(*) > 0 FROM approval_flows));
SELECT setval(pg_get_serial_sequence('approval_flow_detail', 'id'), COALESCE((SELECT MAX(id) FROM approval_flow_detail), 1), (SELECT COUNT(*) > 0 FROM approval_flow_detail));
SELECT setval(pg_get_serial_sequence('quotations', 'id'), COALESCE((SELECT MAX(id) FROM quotations), 1), (SELECT COUNT(*) > 0 FROM quotations));
SELECT setval(pg_get_serial_sequence('quotation_items', 'id'), COALESCE((SELECT MAX(id) FROM quotation_items), 1), (SELECT COUNT(*) > 0 FROM quotation_items));
