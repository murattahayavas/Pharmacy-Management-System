from Product import Product, Drug, OvertheCounter  # Ürün sınıfları
from User import User, Pharmacist, Intern, Manager 
from authentication import Authentication
from functions import show_product_detailed, show_products  # Ürün gösterim ve güncelleme fonksiyon
from store import  Store    # Mağaza sınıfı (eğer gerekiyorsa)
from DatabaseManager import DatabaseManager  # Veritabanı işlemleri

db_manager = DatabaseManager()  # Veritabanına bağlanıyoruz
auth=Authentication(db_manager)
"""

# 'Taha' adlı kullanıcıyı 'Manager' rolüyle ekliyoruz
db_manager.add_user('Taha', '123', can_view_reports=True,role='Manager')

# 'Bob' adlı kullanıcıyı 'Intern' rolüyle ekliyoruz
db_manager.add_user('Bob', '000', can_view_reports=False, role='Intern')

# 'Alice' adlı kullanıcıyı 'Pharmacist' rolüyle ekliyoruz
db_manager.add_user('Alice', '111', can_view_reports=False, role='Pharmacist')
"""
products = db_manager.get_all_products()  # Veritabanından ürünleri alıyoruz
drugs=db_manager.get_all_drugs()
otcs=db_manager.get_all_otc()



def main_menu():
    db_manager=DatabaseManager()
    store=Store(db_manager)
    while True:
    
        print("Eczane Otomasyon Sistemine Hoş Geldiniz!")
        name = input("Lütfen adınızı girin: ")
        password = input("Lütfen parolanızı girin: ")

        personal = auth.authenticate_user(name, password)

        if personal:
            print(f"Merhaba {personal.getName()}! ({personal.getRole()})")
            while True:


                print("\n1. Satış Raporlarını Görüntüle")
                print("2. Çıkış Yap")
                print("3. Kullanıcı İşlemleri")
                print("4. Ürün Bilgileri")
                print("5. Ürün İşlemleri ")
                print("6. Stok Kontrolü")


                choice = input("\nBir seçenek seçin: ")

                

                if choice == "1":
                    auth.view_reports(personal)

                elif choice == "2":
                    print("Çıkış yapılıyor...")
                    
                    print("Veritabanı bağlantısı kapatıldı.")
                    break

                elif choice == "3":
                    if personal.get_role() != "Manager":
                        print("Bu işlem sadece yöneticiye özeldir.")
                    else:
                        # Manager sınıfına ait kullanıcı yönetimi işlemleri
                        User.manage_users(db_manager)

            
                elif choice=="4":
                    if personal.getRole()!="intern":
                        
                        print("\n1) Tüm Ürünleri Listele\n2) İlaçları Listele\n3) OTC leri Listele\n4) Stok Güncelle\n5) Geri Dön")
                        choice=input("\nBir seçenek seçin: ")

                        if choice=="1":
                            show_products(products) #products ları döndürür.

                        elif choice=="2":
                            
                            show_product_detailed(drugs,Drug)
                        
                        elif choice=="3":
                            show_product_detailed(otcs,OvertheCounter)
                        
                        elif choice=="4":
                            print("Anlık Stok Durumu ")
                            db_manager.notify_low_stock()


                        elif choice=="5":
                            print("Geri dönüldü.")
                            

                        else:print("Hatalı seçimde bulundunuz.")

                    else:
                        print("İnternlerin bu alana girme izni yoktur.")

                elif choice=="5":
                    print("1. Ürün Ekle")
                    print("2. Ürünleri Listele")
                    print("3. Ürün Satışı Yap")
                    print("4. Çıkış")

                    choice = input("Seçiminizi yapın : ")
        
                    if choice == "1":
                            print("\n1) İlaç\n2) OvertheCounter\n3) Default")
                            tercih=input("Hangi türde ürün eklemek istiyorsunuz? : ")

                            if tercih=="1":
        
                                store.add_drug_to_store("Parol", 20.5, 50, "2025-12-31", "Analgesic", "Paracetamol")
                                store.add_drug_to_store("Aspirin", 15.0, 100, "2026-05-20", "Anti-inflammatory", "Acetylsalicylic Acid")
                                store.add_drug_to_store("Augmentin", 45.0, 30, "2024-10-15", "Antibiotic", "Amoxicillin-Clavulanate")
                                store.add_drug_to_store("Ventolin", 60.0, 25, "2027-03-10", "Bronchodilator", "Salbutamol")
                                store.add_drug_to_store("Nexium", 55.0, 40, "2026-07-01", "Proton Pump Inhibitor", "Esomeprazole")
                                print("İlaçlar başarıyla eklendi!")




                            elif tercih=="2":
                                
                                store.add_otc_to_store("Omeprazole", 25.00,60,"2026-07-01",5)
                                store.add_otc_to_store("Metformin", 30.40, 200,"2026-07-01",5)
                                store.add_otc_to_store("Paracetamol", 15.75, 100,"2026-07-01",5)
                                print("OvertheCounter ürünler başarıyla eklendi!")

                            
                            elif tercih=="3":
                                store.add_product_to_store("Prednisone", 35.60,70,"2026-07-01")
                                store.add_product_to_store("Ibuprofen", 20.50 ,200,"2026-07-01")
                                store.add_product_to_store("Aspirin",  12.30,150,"2026-07-01")
                                store.add_product_to_store("Amoxicillin",  40.00,50,"2026-07-01")
                                store.add_product_to_store("Cetirizine",  18.90,80,"2026-07-01")
                                print("Ürünler başarıyla eklendi!")

                            elif tercih=="4":
                                "Geri dönüldü..."

                            


                    elif choice=="2":
                        show_products(products) #Tüm ürünleri product tablosunu verir.
                        
                    elif choice=="3":
                        store.sell_product(product_id=1, quantity_sold=1)
                        print("Satış yapıldı.")

                    elif choice=="4":
                        store.generate_sales_report()
            

                elif choice=="6":
                            print("Anlık Stok Durumu ")
                            db_manager.notify_low_stock()


                        
        else:
            print("Kullanıcı adı veya şifre hatalı!")
            
            


# Programı başlat
main_menu()

