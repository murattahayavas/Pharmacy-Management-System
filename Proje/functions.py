from Product import Drug, OvertheCounter  # Sınıfların doğru şekilde import edilmesi gerekiyor.




def show_product_detailed(products, typeP):
    """Ürünlerin detaylı listesini gösteren işlev."""
    if not products:
        print(f"\n{typeP} tablosunda ürün bulunmuyor.")
        return

    elif typeP == Drug:
        products_new = [p for p in products if isinstance(p, Drug)]
        for product in products_new:
            print(f"ID: {product.getId()}, İsim: {product.getName()}, Fiyat: {product.getPrice()} TL, "
                  f"Stok: {product.getQuant()}, SKT: {product.getLast_use()}, Etken Madde: {product.getActSub()}, "
                  f"Tip: {product.getType()}")
    elif typeP == OvertheCounter:
        products_new = [p for p in products if isinstance(p, OvertheCounter)]
        for product in products_new:
            print(f"ID: {product.getId()}, İsim: {product.getName()}, Fiyat: {product.getPrice()} TL, "
                  f"Stok: {product.getQuant()}, SKT: {product.getLast_use()}, İndirim Oranı: {product.getDiscount()}")

    else:
        print("Hatalı tercihte bulundunuz.")

def show_products(products):
    """Tüm ürünleri listeleyen işlev."""
    if not products:
        print("\nStokta ürün bulunmuyor.")
        return
    print("\nMevcut Ürünler:")
    for product in products:
        print(f"ID: {product.getId()}, İsim: {product.getName()}, Fiyat: {product.getPrice()} TL, "
              f"Stok: {product.getQuant()}, SKT: {product.getLast_use()}")

def update_product(products):
    """Ürün bilgilerini güncelleyen işlev."""
    product_id = int(input("\nGüncellemek istediğiniz ürünün ID'sini girin: "))
    product = next((p for p in products if p.getId() == product_id), None)  # Ürün ID'siyle arama yapıyoruz
    if product:
        print("\nÜrün Güncelleme Menüsü:")
        print("1. Fiyatı Güncelle")
        print("2. Stok Miktarını Güncelle")
        choice = input("\nBir seçenek seçin: ")
        if choice == "1":
            new_price = float(input("Yeni fiyatı girin: "))
            product.setPrice(new_price)  # Fiyatı güncelle
            print("Fiyat başarıyla güncellendi.")
        elif choice == "2":
            new_stock = int(input("Yeni stok miktarını girin: "))
            product.setQuant(new_stock)  # Stok miktarını güncelle
            print("Stok başarıyla güncellendi.")
        else:
            print("Geçersiz seçim!")
    else:
        print("Ürün bulunamadı!")
