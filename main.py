import psycopg

DB_HOST = "localhost"
DB_PORT = 5433
DB_USER = "postgres"
DB_PASS = "1234"
DB_NAME = "tarea_db"

def conn(db):
    """Conecta a PostgreSQL"""
    return psycopg.connect(
        host=DB_HOST, port=DB_PORT,
        user=DB_USER, password=DB_PASS,
        dbname=db
    )

def show_tables(cur, title="Tablas en public"):
    cur.execute("""SELECT table_name 
                   FROM information_schema.tables 
                   WHERE table_schema='public' 
                   ORDER BY table_name;""")
    print(f"\n📋 {title}:")
    for (t,) in cur.fetchall():
        print(" -", t)

def show_columns(cur, table):
    cur.execute("""SELECT column_name, data_type, is_nullable
                   FROM information_schema.columns
                   WHERE table_schema='public' AND table_name=%s
                   ORDER BY ordinal_position;""", (table,))
    print(f"\n🧩 Columnas de [{table}]:")
    for col, dtype, nullok in cur.fetchall():
        print(f"  • {col:<15} {dtype:<15} NULLABLE={nullok}")

def main():
    with conn("postgres") as c:
        c.autocommit = True
        with c.cursor() as cur:
            cur.execute("SELECT 1 FROM pg_database WHERE datname=%s;", (DB_NAME,))
            if cur.fetchone() is None:
                cur.execute(f"CREATE DATABASE {DB_NAME};")
                print(f"🆕 Base de datos creada: {DB_NAME}")
            else:
                print(f"ℹ️ Base de datos ya existe: {DB_NAME}")

    with conn(DB_NAME) as c, c.cursor() as cur:
        print("\n=== CREAR TABLAS ===")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id SERIAL PRIMARY KEY,
                nombre VARCHAR(50) NOT NULL,
                correo VARCHAR(100)
            );
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS pedidos (
                id SERIAL PRIMARY KEY,
                cliente_id INT REFERENCES clientes(id),
                producto VARCHAR(50),
                cantidad INT
            );
        """)
        c.commit()
        show_tables(cur)
        show_columns(cur, "clientes")
        show_columns(cur, "pedidos")

        print("\n=== ADD COLUMN (clientes.telefono) ===")
        cur.execute("ALTER TABLE clientes ADD COLUMN IF NOT EXISTS telefono VARCHAR(20);")
        c.commit()
        show_columns(cur, "clientes")

        print("\n=== RENAME COLUMN (clientes.correo -> clientes.email) ===")
        cur.execute("ALTER TABLE clientes RENAME COLUMN correo TO email;")
        c.commit()
        show_columns(cur, "clientes")

        print("\n=== DROP COLUMN (clientes.telefono) ===")
        cur.execute("ALTER TABLE clientes DROP COLUMN IF EXISTS telefono;")
        c.commit()
        show_columns(cur, "clientes")

        print("\n=== ADD CHECK (pedidos.cantidad > 0) ===")
        cur.execute("""
            ALTER TABLE pedidos
            ADD CONSTRAINT chk_cantidad_pos CHECK (cantidad > 0);
        """)
        c.commit()
        print("✅ Constraint agregado: chk_cantidad_pos")

        print("\n=== DROP TABLE (pedidos) ===")
        cur.execute("DROP TABLE IF EXISTS pedidos;")
        c.commit()
        show_tables(cur)

if __name__ == "__main__":
    main()