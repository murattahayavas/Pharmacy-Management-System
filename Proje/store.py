from DatabaseManager import DatabaseManager
db_manager=DatabaseManager

class Store:
    def __init__(self,db_manager):
        self.db_manager = db_manager

    def add_product_to_store(self, name, price,quantity,last_use):
        self.db_manager.add_product(name, price,quantity,last_use)

    def add_drug_to_store(self,name, price, quantity, last_use, type, active_sub):
        self.db_manager.add_drug(name, price,quantity,last_use,type,active_sub)
        self.db_manager.add_product(name, price,quantity,last_use)

    def add_otc_to_store(self, name, price,quantity,last_use,discount):
        self.db_manager.add_otc(name, price,quantity,last_use,discount)
        self.db_manager.add_product(name, price,quantity,last_use)

    def sell_product(self, product_id, quantity_sold):
        products = self.db_manager.get_all_products()
        for product in products:
            if product.getId() == product_id:
                if product.getQuant() >= quantity_sold:
                    new_quantity = product.getQuant() - quantity_sold
                    total_price = quantity_sold * product.getPrice()  # Birim fiyat * satılan miktar
                    self.db_manager.update_product(product_id, new_quantity)

                    
                    # Satışı kaydet
                    self.db_manager.record_sale(product_id, product.getName(), quantity_sold, total_price)
                    print(f"Satış başarılı: {quantity_sold} adet {product.getName()} satıldı.")
                else:
                    print("Yetersiz stok!")
                break


    def generate_sales_report(self):
        sales = self.db_manager.get_sales()
        if not sales:
            return None  # Eğer satış yoksa, None döner
        
        return sales  # Satış bilgilerini döner
