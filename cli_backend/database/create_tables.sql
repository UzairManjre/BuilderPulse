-- 1️⃣ Create database if not exists
-- Note: PostgreSQL does not have "IF NOT EXISTS" for CREATE DATABASE in older versions
-- You can check manually in psql or use plpgsql block. Here’s the simple way:
-- \c postgres
DO $$
BEGIN
   IF NOT EXISTS (SELECT FROM pg_database WHERE datname = 'builderpulse') THEN
      CREATE DATABASE builderpulse;
   END IF;
END
$$;

-- 2️⃣ Connect to the database
-- \c builderpulse;

-- =========================
-- 3️⃣ Users Table
-- =========================
CREATE TABLE IF NOT EXISTS users (
    user_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL, -- Admin, ProjectManager, SiteEngineer, Client
    logged_in BOOLEAN DEFAULT FALSE
);

-- =========================
-- 4️⃣ Projects Table
-- =========================
CREATE TABLE IF NOT EXISTS projects (
    project_id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    budget NUMERIC(15,2) NOT NULL,
    manager_id INT NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    current_expense NUMERIC(15,2) DEFAULT 0.0,
    status VARCHAR(50) DEFAULT 'NotStarted'
);

-- =========================
-- 5️⃣ Tasks Table
-- =========================
CREATE TABLE IF NOT EXISTS tasks (
    task_id SERIAL PRIMARY KEY,
    project_id INT NOT NULL REFERENCES projects(project_id) ON DELETE CASCADE,
    title VARCHAR(150) NOT NULL,
    description TEXT,
    assigned_to INT NOT NULL REFERENCES users(user_id),
    assigned_by INT NOT NULL REFERENCES users(user_id),
    status VARCHAR(50) DEFAULT 'Pending',
    start_date DATE,
    end_date DATE
);

-- =========================
-- 6️⃣ Documents Table
-- =========================
CREATE TABLE IF NOT EXISTS documents (
    doc_id SERIAL PRIMARY KEY,
    project_id INT NOT NULL REFERENCES projects(project_id) ON DELETE CASCADE,
    name VARCHAR(150) NOT NULL,
    type VARCHAR(50) NOT NULL, -- Blueprint, Permit, Contract
    upload_date DATE NOT NULL,
    file_path TEXT NOT NULL,
    uploaded_by INT NOT NULL REFERENCES users(user_id),
    note TEXT
);

-- =========================
-- 7️⃣ Expenses Table
-- =========================
CREATE TABLE IF NOT EXISTS expenses (
    expense_id SERIAL PRIMARY KEY,
    project_id INT NOT NULL REFERENCES projects(project_id) ON DELETE CASCADE,
    amount NUMERIC(15,2) NOT NULL,
    description TEXT,
    expense_date DATE NOT NULL,
    category VARCHAR(100) DEFAULT 'General'
);

-- =========================
-- 8️⃣ Vendors Table
-- =========================
CREATE TABLE IF NOT EXISTS vendors (
    vendor_id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    email VARCHAR(150)
);

-- =========================
-- 9️⃣ Materials Table
-- =========================
CREATE TABLE IF NOT EXISTS materials (
    material_id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    quantity_available NUMERIC(15,2) DEFAULT 0.0,
    unit VARCHAR(50) NOT NULL,
    vendor_id INT REFERENCES vendors(vendor_id) ON DELETE SET NULL
);

-- =========================
-- 1️⃣0️⃣ Invoices Table
-- =========================
CREATE TABLE IF NOT EXISTS invoices (
    invoice_id SERIAL PRIMARY KEY,
    project_id INT NOT NULL REFERENCES projects(project_id) ON DELETE CASCADE,
    client_id INT NOT NULL REFERENCES users(user_id),
    amount NUMERIC(15,2) NOT NULL,
    invoice_date DATE NOT NULL,
    status VARCHAR(50) DEFAULT 'Unpaid'
);

-- =========================
-- 1️⃣1️⃣ Project-User Assignment Table
-- =========================
CREATE TABLE IF NOT EXISTS project_users (
    project_id INT NOT NULL REFERENCES projects(project_id) ON DELETE CASCADE,
    user_id INT NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    PRIMARY KEY (project_id, user_id)
);

-- =========================
-- 1️⃣2️⃣ Reports Table
-- =========================
CREATE TABLE IF NOT EXISTS reports (
    report_id SERIAL PRIMARY KEY,
    project_id INT NOT NULL REFERENCES projects(project_id) ON DELETE CASCADE,
    content TEXT NOT NULL,
    visibility VARCHAR(50) DEFAULT 'admin',
    generated_on DATE NOT NULL DEFAULT CURRENT_DATE
);
