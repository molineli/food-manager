# database/db_connection.py
import sqlite3
import threading


class DatabaseConnectionManager:
    """
    数据库连接管理器（单例模式）
    确保全局只有一个数据库连接实例，节省资源并避免文件锁问题。
    """
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, db_path="food_manager.db"):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(DatabaseConnectionManager, cls).__new__(cls)

                # 初始化连接
                # check_same_thread=False 允许在多线程环境（如 AI Agent并发）中共享此连接
                cls._instance.connection = sqlite3.connect(db_path, check_same_thread=False)

                # 设置 row_factory 为 sqlite3.Row，这样查询结果就可以像字典一样通过列名访问 (如 row['username'])
                cls._instance.connection.row_factory = sqlite3.Row

        return cls._instance

    def get_connection(self):
        """获取底层共享的 sqlite3.Connection 对象"""
        return self.connection

    def close_connection(self):
        """关闭连接（通常在程序退出时调用）"""
        if self.connection:
            self.connection.close()