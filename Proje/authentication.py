
import sqlite3
from User import Intern, Manager, Pharmacist, User
from DatabaseManager import DatabaseManager
from store import Store

class Authentication:
    def __init__(self, db_manager):
        self.db_manager = db_manager  # db_manager artık burada bir özellik
        self.store = Store(db_manager)  # Store nesnesi doğrudan burada başlatılıyor

    def authenticate_user(self, name, password):
        """Veritabanından kullanıcıyı ad ve şifreyle doğrular."""
        user_data = self.db_manager.authenticate_user(name, password)  # Veritabanı üzerinden kullanıcı doğrulama
        if user_data:
            if user_data['role'] == 'Pharmacist':
                return Pharmacist(user_data['id'], user_data['name'], user_data['can_view_reports'], user_data['role'])
            elif user_data['role'] == 'Intern':
                return Intern(user_data['id'], user_data['name'], user_data['can_view_reports'], user_data['role'])
            elif user_data['role'] == 'Manager':
                return Manager(user_data['id'], user_data['name'], user_data['can_view_reports'], user_data['role'])
            else:
                print(f"Unknown role: {user_data['role']}")
        return None

    def view_reports(self, user):
        """Kullanıcının raporları görme yetkisini kontrol eder."""
        if user.can_view_reports():
            sales_report = self.store.generate_sales_report()
            if not sales_report:
                print("Henüz bir satış yapılmadı.")
            else:
                print(f"{user.getName()} raporları görüntülüyor...")  
                print("Satış Raporu:")
                self.store.generate_sales_report()  # Store nesnesi üzerinden rapor oluşturuluyor
                for sale in sales_report:
                    print(f"Ürün ID: {sale[1]}, Satılan Miktar: {sale[2]}, Toplam Fiyat: {sale[3]:.2f}, Tarih: {sale[4]}")

                
                
        else:
            print("Yetkisiz erişim! Bu kullanıcı raporları görüntüleyemez.")

    def close(self):
        """Bağlantıyı kapatır."""
        self.db_manager.close()
