from db import MariaDB

if __name__ == "__main__":
    db = MariaDB(
        user="root",
        password="root",
        database="lto",
    )

    db.close()