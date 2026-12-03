from app import app
from extensions import db

def main():
    with app.app_context():
        print("URL:", str(db.engine.url), flush=True)
        with db.engine.connect() as conn:
            dbname = conn.exec_driver_sql("SELECT DATABASE()").scalar()
            print("DB:", repr(dbname), flush=True)
            tables = conn.exec_driver_sql("SHOW TABLES").fetchall()
            table_names = [row[0] for row in tables]
            print("Tables (", len(table_names), "):", table_names, flush=True)

if __name__ == "__main__":
    main()


