import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from app.database import check_database, init_db


def main():
    init_db()
    status = check_database()
    print(
        f"Database check => connected={status['connected']} working={status['working']}"
    )

    if not status.get("working"):
        print("Database is not working correctly.")
        raise SystemExit(1)

    print("Database smoke test passed.")


if __name__ == "__main__":
    main()
