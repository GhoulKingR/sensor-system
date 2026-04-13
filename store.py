import sqlite3

class StorageException(Exception):
    pass

class Store:
    def __init__(self):
        try:
            self._conn = sqlite3.connect('sensor_data.db')
            cursor = self._conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS temperature (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    value REAL NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            self._conn.commit()
        except sqlite3.Error as e:
            raise StorageException(e)

    def log(self, data):
        try:
            cursor = self._conn.cursor()    
            cursor.execute(
                'INSERT INTO temperature (value) VALUES (?)', (data,))
            self._conn.commit()
            print(f"Current Temp: {data}")
        except sqlite3.Error as e:
            raise StorageException(e)
    
    def pull_recent(self, count):
        """Pulls the latest count records from SQLite."""
        try:
            cursor = self._conn.cursor()
            cursor.execute(f'''
                SELECT value FROM (
                    SELECT id, value FROM temperature ORDER BY id DESC LIMIT {count}
                ) ORDER BY id ASC
            ''')
            rows = cursor.fetchall()
            
            data = [float(row[0]) for row in rows]
            return data
        
        except Exception as e:
            raise StorageException(f"Database Read Error: {e}")
    
    def close(self):
        self._conn.close()