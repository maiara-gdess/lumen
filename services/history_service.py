# services/history_service.py
# servico para historico de objetos reconhecidos
import sqlite3
from datetime import datetime

class HistoryService:
    def __init__(self, db_path="database/lumen.db"):
        self.db_path = db_path
        self._create_table()

    def _create_table(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    object_name TEXT,
                    date_time TEXT
                )
            """)

    def save_object(self, object_name):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT INTO history (object_name, date_time) VALUES (?, ?)",
                (object_name, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            )

    def list_history(self):
        with sqlite3.connect(self.db_path) as conn:
            return conn.execute("SELECT * FROM history").fetchall()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="HistoryService CLI")
    parser.add_argument("action", choices=["save", "list"], help=" ação: save ou list ")
    parser.add_argument("--object", dest="object_name", help=" nome do objeto para salvar ")
    args = parser.parse_args()

    svc = HistoryService()
    if args.action == "save":
        if not args.object_name:
            raise SystemExit("--object é obrigatório para ação save")
        svc.save_object(args.object_name)
        print(f"Salvo: {args.object_name}")
    else:
        rows = svc.list_history()
        for row in rows:
            print(row)