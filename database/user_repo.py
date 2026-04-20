# database/user_repo.py

class UserRepository:
    def __init__(self, db_manager):
        # 从管理器获取底层共享的连接
        self.conn = db_manager.get_connection()

    def create_table(self):
        """负责自己表的结构定义"""
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT
            )
        ''')
        self.conn.commit()

    def add_user(self, username, email):
        """具体业务的写入操作"""
        cursor = self.conn.cursor()
        try:
            cursor.execute('INSERT INTO users (username, email) VALUES (?, ?)', (username, email))
            self.conn.commit()
            return cursor.lastrowid
        except Exception as e:
            self.conn.rollback()
            print(f"Error adding user: {e}")
            return None

    def get_user(self, user_id):
        """具体业务的读取操作"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        return cursor.fetchone() # 因为设置了 Row factory，返回的可以直接当字典用