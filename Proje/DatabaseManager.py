import sqlite3, datetime
from Product import Drug, OvertheCounter, Product
from User import User
import time

class DatabaseManager:
    def __init__(self, db_name="new.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(db_name, check_same_thread=False, timeout=15)
        self.create_tables()

    def create_tables(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL,
                    quant INTEGER NOT NULL,
                    last_use TEXT NOT NULL
                )
            ''')

            cursor.execute('''
                CREATE TABLE IF NOT EXISTS drugs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL,
                    quant INTEGER NOT NULL,
                    last_use TEXT NOT NULL,
                    type TEXT NOT NULL,
                    active_sub TEXT NOT NULL
                )
            ''')

            cursor.execute('''
                CREATE TABLE IF NOT EXISTS overthecounter (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL,
                    quant INTEGER NOT NULL,
                    last_use TEXT NOT NULL,
                    discount REAL NOT NULL
                )
            ''')

            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    password TEXT NOT NULL,
                    can_view_reports BOOLEAN DEFAULT 0,
                    role TEXT NOT NULL DEFAULT 'Intern'
                )
            ''')

            cursor.execute('''
                CREATE TABLE IF NOT EXISTS sales (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_id INTEGER,
                    product_name TEXT,
                    quantity_sold INTEGER,
                    total_price REAL,
                    date TEXT,
                    FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
                )
            ''')

    def add_product(self, name, price, quant, last_use):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO products (name, price, quant, last_use)
                VALUES (?, ?, ?, ?)
            ''', (name, price, quant, last_use))

    def add_drug(self, name, price, quant, last_use, type, active_sub):
        retries = 5
        while retries > 0:
            try:
                with sqlite3.connect(self.db_name) as conn:
                    cursor = conn.cursor()
                    cursor.execute('BEGIN TRANSACTION;')

                    cursor.execute('''
                        INSERT INTO drugs (name, price, quant, last_use, type, active_sub)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (name, price, quant, last_use, type, active_sub))

                    conn.commit()
                break
            except sqlite3.OperationalError:
                print(f"Database is locked. Retrying... {retries} attempts left")
                time.sleep(1)
                retries -= 1
            except Exception as e:
                print(f"Unexpected error: {e}")
                break

    def add_otc(self, name, price, quant, last_use, discount):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO overthecounter (name, price, quant, last_use, discount)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, price, quant, last_use, discount))

    def get_all_products(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM products")
            rows = cursor.fetchall()
            return [Product.from_db(row) for row in rows]

    def get_all_drugs(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM drugs")
            rows = cursor.fetchall()
            return [Drug.from_db(row) for row in rows]

    def get_all_otc(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM overthecounter")
            rows = cursor.fetchall()
            return [OvertheCounter.from_db(row) for row in rows]

    def update_product(self, product_id, quant):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE products SET quant = ? WHERE id = ?",
                (quant, product_id)
            )


    def delete_product_from_products(self, product_name):
        """'products' tablosundan ürünü siler."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE name = ?", (product_name,))
            if cursor.rowcount == 0:
                print(f"Ürün {product_name} 'products' tablosunda bulunamadı.")
                return False
            print(f"Ürün {product_name} 'products' tablosundan silindi.")
            return True

    def delete_product_from_drugs(self, product_name):
        """'drugs' tablosundan ürünü siler."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM drugs WHERE name = ?", (product_name,))
            if cursor.rowcount == 0:
                print(f"İlaç {product_name} 'drugs' tablosunda bulunamadı.")
                return False
            print(f"İlaç {product_name} 'drugs' tablosundan silindi.")
            return True

    def delete_product_from_otc(self, product_name):
        """'overthecounter' tablosundan ürünü siler."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM overthecounter WHERE name = ?", (product_name,))
            if cursor.rowcount == 0:
                print(f"OTC {product_name} 'overthecounter' tablosunda bulunamadı.")
                return False
            print(f"OTC {product_name} 'overthecounter' tablosundan silindi.")
            return True
    
    
    def delete_product_by_name(self, product_name):
        silindi = False  # En az bir tabloyu silme işlemi başarıyla yapılıp yapılmadığını izlemek için bir değişken

        try:
            # Ürünleri sırasıyla silme işlemleri
            if self.delete_product_from_products(product_name):
                silindi = True  # 'products' tablosu başarılı bir şekilde silindi
            else:
                print(f"Ürün {product_name} 'products' tablosunda bulunamadı.")

            if self.delete_product_from_drugs(product_name):
                silindi = True  # 'drugs' tablosu başarılı bir şekilde silindi
            else:
                print(f"İlaç {product_name} 'drugs' tablosunda bulunamadı.")

            if self.delete_product_from_otc(product_name):
                silindi = True  # 'overthecounter' tablosu başarılı bir şekilde silindi
            else:
                print(f"OTC {product_name} 'overthecounter' tablosunda bulunamadı.")
            
            if silindi:  # Eğer en az bir silme işlemi başarılı olduysa
                print(f"Ürün {product_name} ve ilişkili veriler başarıyla silindi.")
                return True
            else:
                print(f"Hiçbir tabloya {product_name} ürünü silinemedi.")
                return False

        except Exception as e:
            print(f"Silme işlemi sırasında bir hata oluştu: {e}")
            return False




    def get_all_users(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users")
            rows = cursor.fetchall()
            return [{"id": row[0], "name": row[1], "can_view_reports": row[3], "role": row[4]} for row in rows]

    def get_user_by_id(self, user_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
            row = cursor.fetchone()
            if row:
                return {"id": row[0], "name": row[1], "can_view_reports": row[3], "role": row[4]}
            return None

    def add_user(self, name, password, role='Intern', can_view_reports=False):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (name, password, can_view_reports, role)
                VALUES (?, ?, ?, ?)
            ''', (name, password, can_view_reports, role))

    def authenticate_user(self, name, password):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''SELECT * FROM users WHERE name = ? AND password = ?''', (name, password))
            user = cursor.fetchone()

            if user:
                return {"id": user[0], "name": user[1], "can_view_reports": bool(user[3]), "role": user[4]}
            return None


    def update_user(self, user_id, name=None, password=None, can_view_reports=None):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            if name:
                cursor.execute('UPDATE users SET name = ? WHERE id = ?', (name, user_id))
            if password:
                cursor.execute('UPDATE users SET password = ? WHERE id = ?', (password, user_id))
            if can_view_reports is not None:
                cursor.execute('UPDATE users SET can_view_reports = ? WHERE id = ?', (can_view_reports, user_id))

    def delete_user(self, user_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                DELETE FROM users WHERE id = ?
            ''', (user_id,))
            conn.commit()  # Değişiklikleri onayla
            return cursor.rowcount > 0  # Silinen satır sayısına göre başarı durumunu döndür


    def check_stock(self, product_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT stock FROM products WHERE id = ?", (product_id,))
            result = cursor.fetchone()
            if result:
                stock = result[0]
                print(f"Ürünün mevcut stok miktarı: {stock}")
                return stock
            else:
                print("Ürün bulunamadı.")
                return None

    def reduce_stock(self, product_id, amount):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE products SET quant = quant - ? WHERE id = ? AND quant >= ?",
                (amount, product_id, amount)
            )
            if cursor.rowcount == 0:
                print("Stok yetersiz veya ürün bulunamadı.")
                return False
            print("Stok başarıyla güncellendi.")
            return True

    def notify_low_stock(self, threshold=25):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, quant FROM products WHERE quant <= ?", (threshold,))
            rows = cursor.fetchall()
            if rows:
                print("Stok uyarısı! Aşağıdaki ürünlerin stoğu azalmış:")
                for row in rows:
                    print(f"ID: {row[0]}, Ürün: {row[1]}, Mevcut Stok: {row[2]}")
            else:
                print("Tüm ürünlerin stoğu yeterli.")

    def record_sale(self, product_id, product_name, quantity_sold, total_price):
        date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            # Satışı kaydet
            cursor.execute(
                "INSERT INTO sales (product_id, product_name, quantity_sold, total_price, date) VALUES (?, ?, ?, ?, ?)",
                (product_id, product_name, quantity_sold, total_price, date)
            )



    def get_sales(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM sales")
            return cursor.fetchall()
        

    def get_unique_product_count(self):

        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(DISTINCT name) FROM products")
            result = cursor.fetchone()
            return result[0] if result else 0

    def get_unique_drug_count(self):
        """İlaçlar tablosundaki farklı ilaç çeşitlerinin sayısını döner."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(DISTINCT name) FROM drugs")
            result = cursor.fetchone()
            return result[0] if result else 0

    def get_unique_otc_count(self):
        """Overthecounter tablosundaki farklı OTC çeşitlerinin sayısını döner."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(DISTINCT name) FROM overthecounter")
            result = cursor.fetchone()
            return result[0] if result else 0
        

    def count_low_stock_drugs(self):
   
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM products WHERE quant < 25")
            count = cursor.fetchone()[0]
            return count

    def get_daily_sales_count(self):
        """Günlük toplam satış miktarını döndürür."""
        today_date = datetime.datetime.now().strftime("%Y-%m-%d")
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT SUM(quantity_sold) FROM sales WHERE date LIKE ?",
                (f"{today_date}%",)
            )
            total_sales = cursor.fetchone()[0]
            return total_sales if total_sales else 0

    def count_approaching_low_stock(self, threshold=10):
        """Stok miktarı belirtilen eşiğe yaklaşan ürünlerin sayısını döndürür."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT COUNT(*) 
                FROM products 
                WHERE quant <= ?
                """,
                (threshold,)
            )
            count = cursor.fetchone()[0]
            return count
        


    def get_product_by_id(self, product_id):
        # Genel ürün
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
            row = cursor.fetchone()
            if row:
                return Product.from_db(row)
        
        # İlaç
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM drugs WHERE id = ?", (product_id,))
            row = cursor.fetchone()
            if row:
                return Drug.from_db(row)
        
        # OTC
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM overthecounter WHERE id = ?", (product_id,))
            row = cursor.fetchone()
            if row:
                return OvertheCounter.from_db(row)

        return None  # Ürün bulunamadı
    


    def delete_product(self, product_id):
        # Genel ürün
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
            if cursor.rowcount > 0:
                return True
        
        # İlaç
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM drugs WHERE id = ?", (product_id,))
            if cursor.rowcount > 0:
                return True
        
        # OTC
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM overthecounter WHERE id = ?", (product_id,))
            if cursor.rowcount > 0:
                return True
        
        return False  # Ürün bulunamadı






    def close(self):
        self.conn.close()
