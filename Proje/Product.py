class Product:
    def __init__(self, id=None, name="", price=0.0, quant=0, last_use=""):
        self.id = id
        self.name = name
        self.price = price
        self.quant = quant
        self.last_use = last_use

    def getId(self):
        return self.id

    def getName(self):
        return self.name

    def getPrice(self):
        return self.price

    def getQuant(self):
        return self.quant

    def getLast_use(self):
        return self.last_use

    def setId(self, id):
        self.id = id

    def setName(self, name):
        self.name = name

    def setPrice(self, price):
        self.price = price

    def setQuant(self, quant):
        self.quant = quant

    def setLast_use(self, last_use):
        self.last_use = last_use

    def updatePrice(self, new_price):
        self.setPrice(new_price)
        print(f"Fiyat güncellendi: {self.getName()} - Yeni Fiyat: {self.getPrice()}")

    def updateExpirationDate(self, new_expiration_date):
        self.setLast_use(new_expiration_date)
        print(f"SKT güncellendi: {self.getName()} - Yeni SKT: {self.getLast_use()}")

    def updateStock(self, new_stock):
        self.setQuant(new_stock)
        print(f"Stok güncellendi: {self.getName()} - Yeni Stok: {self.getQuant()}")

    def display_info(self):
        print(f"ID: {self.id}, Name: {self.name}, Price: {self.price:.2f}, Quantity: {self.quant}, Last Use: {self.last_use}")


    def save_to_db(self, db_manager):
        """Database'e kaydetme fonksiyonu"""
        db_manager.add_product(self.name,self.price,self.quant,self.last_use)
        
    @staticmethod
    def from_db(data):
        """Veritabanından gelen raw verilerle Product nesnesi oluşturur."""
        return Product(id=data[0], name=data[1], price=data[2], quant=data[3], last_use=data[4])

class Drug(Product):
    def __init__(self, id, name, price, quant, last_use, type, active_sub):
        super().__init__(id, name, price, quant, last_use)
        self.type = type
        self.active_sub = active_sub

    def getType(self):
        return self.type

    def getActSub(self):
        return self.active_sub

    def save_to_db(self, db_manager):
        """Drug ürününü veritabanına kaydetme"""
        db_manager.add_drug(self.name, self.price, self.quant, self.last_use, self.type, self.active_sub)

    @staticmethod
    def from_db( data):
        """Veritabanından gelen raw verilerle Drug nesnesi oluşturur"""
        return Drug(id=data[0], name=data[1], price=data[2], quant=data[3], last_use=data[4], type=data[5], active_sub=data[6])

class OvertheCounter(Product):
    def __init__(self, id, name, price, quant, last_use, discount):
        super().__init__(id, name, price, quant, last_use)
        self.discount = discount

    def getDiscount(self):
        return self.discount

    def setDiscount(self, di):
        self.discount = di


    def save_to_db(self, db_manager):
        """OvertheCounter ürününü veritabanına kaydetme"""
        db_manager.add_otc(self.name,self.price,self.quant,self.last_use,self.discount)

    @staticmethod
    def from_db(data):
        """Veritabanından gelen raw verilerle OvertheCounter nesnesi oluşturur"""
        return OvertheCounter(id=data[0], name=data[1], price=data[2], quant=data[3], last_use=data[4], discount=data[5])