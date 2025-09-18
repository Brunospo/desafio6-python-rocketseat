import sqlite3
import os

DB_PATH = "storage.db"

def initialize_database():
    if not os.path.exists(DB_PATH):
        print("Criando banco de dados...")
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        with open("init/schema.sql", "r", encoding="utf-8") as f:
            cursor.executescript(f.read())

        conn.commit()
        conn.close()
        print("Banco criado com sucesso.")
    else:
        print("Banco já existe. Nenhuma ação necessária.")

if __name__ == "__main__":
    initialize_database()
    