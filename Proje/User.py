# user.py
from abc import ABC, abstractmethod
from Product import Product, Drug, OvertheCounter

class User(ABC):
    def __init__(self, user_id,name, role,can_view_reports):
        self.__name = name
        self.__role = role
        self.__user_id = user_id
        self.__can_view_reports=can_view_reports

    def getRole(self):
        return self.__role

    def getName(self):
        return self.__name

    def getId(self):
        return self.__user_id

    @abstractmethod
    def can_view_reports(self):
        return False

    @classmethod
    def create_user(cls, user_id, name, role, can_view_reports):
        role = role.lower()
        if role == "manager":
            return Manager(user_id, name, role, can_view_reports)
        elif role == "pharmacist":
            return Pharmacist(user_id, name, role, can_view_reports)
        elif role == "intern":
            return Intern(user_id, name, role, can_view_reports)
        else:
            raise ValueError("Geçersiz rol. Kullanıcı oluşturulamadı.")
    @classmethod
    def manage_users(cls, db_manager):
        while True:
            print("\nKullanıcı Yönetim Menüsü:")
            print("1. Kullanıcı Bilgilerini Göster")
            print("2. Kullanıcı Ekle")
            print("3. Kullanıcı Sil")
            print("4. Geri Dön")

            choice = input("\nBir seçenek seçin: ")
            
            if choice == "1":
                print("\nKayıtlı Kullanıcılar:")
                users = db_manager.get_all_users() 
                # Veritabanından tüm kullanıcıları al


                print(f"{'ID':<5} {'Ad':<15} {'Rol':<15} {'Rapor Görüntüleme':<20}")
                print("-" * 55)
                for user in users:
                    rapor_durumu = "Evet" if user['can_view_reports'] else "Hayır"
                    print(f"{user['id']:<5} {user['name']:<15} {user['role'].capitalize():<15} {rapor_durumu:<20}")



            elif choice == "2":
                print("\n1) Manager\n2) Pharmacist\n3) Intern")

                role_choice = input("\nBir seçenek seçin: ")
                name = input("İsim: ")
                password = input("Şifre: ")

                try:
                    role_map = {"1": "Manager", "2": "Pharmacist", "3": "Intern"}
                    role = role_map[role_choice]
                    can_view_reports = role == "Manager" or role == "Pharmacist"  # Yöneticiler ve eczacılar raporları görebilir
                    db_manager.add_user(name, password, role,can_view_reports)  # Kullanıcıyı veritabanına ekle
                    print(f"Yeni kullanıcı eklendi.\nİsim: {name}, Rol: {role}, Rapor Görüntüleme: {'Evet' if can_view_reports else 'Hayır'}")
                except KeyError:
                    print("Geçersiz seçenek! Kullanıcı eklenemedi.")

            elif choice == "3":
                try:
                    user_id = int(input("\nSilmek istediğiniz kullanıcının ID'sini girin: "))
                    user = db_manager.get_user_by_id(user_id)  # Belirtilen ID'ye sahip kullanıcıyı veritabanından al

                    if user:
                        confirm = input(f"{user['name']} adlı kullanıcıyı silmek istediğinize emin misiniz? (E/H): ").lower()
                        if confirm == "e":
                            db_manager.delete_user(user_id)  # Kullanıcıyı veritabanından sil
                            print(f"{user['name']} başarıyla silindi.")
                        else:
                            print("Kullanıcı silme işlemi iptal edildi.")
                    else:
                        print("Belirtilen ID'ye sahip kullanıcı bulunamadı.")
                except ValueError:
                    print("Geçersiz giriş! Lütfen doğru bir ID girin.")
            
            elif choice == "4":
                print("Ana menüye dönülüyor...")
                break

            else:
                print("Geçersiz seçim!")






class Pharmacist(User):
    def __init__(self, user_id, name, role,can_view_reports):
        super().__init__(user_id,name, role="Pharmacist", can_view_reports=False)

    def can_view_reports(self):
        return False


    def get_role(self):
        return "Pharmacist"

class Intern(User):
    def __init__(self, user_id, name, role,can_view_reports):
        super().__init__(user_id,name, "Intern", can_view_reports)

    def can_view_reports(self):
        return False
    
    def get_role(self):
        return "Intern"



class Manager(User):
    def __init__(self, user_id, name, role,can_view_reports):
        super().__init__(user_id,name, "Manager",can_view_reports )

    def can_view_reports(self):
        return True
    
    def get_role(self):
        return "Manager"
