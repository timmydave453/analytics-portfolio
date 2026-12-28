"""Run the SQL demonstration against the public, aggregated sample CSV."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "station-distribution-sample.csv"

def main():
    with DATA.open(newline="", encoding="utf-8") as csv_file:
        rows = [(r["station"], int(r["orders"]), int(r["rice_bags"]),
                 int(r["oil_units"]), int(r["outstanding_ngn"]))
                for r in csv.DictReader(csv_file)]
    with sqlite3.connect(":memory:") as db:
        db.execute("""CREATE TABLE station_distribution (
            station TEXT PRIMARY KEY, orders INTEGER NOT NULL CHECK (orders >= 0),
            rice_bags INTEGER NOT NULL CHECK (rice_bags >= 0),
            oil_units INTEGER NOT NULL CHECK (oil_units >= 0),
            outstanding_ngn INTEGER NOT NULL CHECK (outstanding_ngn >= 0)
        )""")
        db.executemany("INSERT INTO station_distribution VALUES (?, ?, ?, ?, ?)", rows)
        statement = ""
        for line in (ROOT / "queries.sql").read_text(encoding="utf-8").splitlines(True):
            statement += line
            if sqlite3.complete_statement(statement):
                cursor = db.execute(statement)
                if cursor.description:
                    print(" | ".join(c[0] for c in cursor.description))
                    for row in cursor:
                        print(" | ".join(str(value) for value in row))
                    print()
                statement = ""
        if statement.strip():
            raise ValueError("Incomplete SQL statement.")

if __name__ == "__main__":
    main()
