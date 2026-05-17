import sys
import pymysql


class MariaDB:
    conn: pymysql.Connection
    cursor: pymysql.cursors.Cursor

    def __init__(self, user: str, password: str, database: str, host: str = "127.0.0.1", port: int = 3306):
        try:
            self.conn = pymysql.connect(
                user=user,
                password=password,
                host=host,
                port=port,
                database=database
            )
        except pymysql.Error as e:
            print(f"Error connecting to MariaDB: {e}")
            sys.exit(1)

        self.cursor = self.conn.cursor()

    def cur(self) -> pymysql.cursors.Cursor:
        return self.cursor

    def commit(self):
        self.conn.commit()

    def close(self):
        self.conn.close()