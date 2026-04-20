# database/recipe_repo.py

class RecipeRepository:
    def __init__(self, db_manager):
        # 同样获取那个共享的底层连接
        self.conn = db_manager.get_connection()

    def create_table(self):
        """全新的表结构，和 user 表完全无关"""
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS recipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                recipe_name TEXT NOT NULL,
                ingredients TEXT,
                instructions TEXT
            )
        ''')
        self.conn.commit()

    def add_recipe(self, name, ingredients, instructions):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO recipes (recipe_name, ingredients, instructions) VALUES (?, ?, ?)',
            (name, ingredients, instructions)
        )
        self.conn.commit()