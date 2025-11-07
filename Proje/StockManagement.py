import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QFormLayout, QLineEdit, QPushButton, 
    QComboBox, QTableWidget, QTableWidgetItem, QMessageBox, QLabel,QInputDialog
)
from PyQt5.QtCore import Qt
from DatabaseManager import DatabaseManager
from Product import Drug,Product,OvertheCounter

class StockManagement(QWidget):
    def __init__(self):
        super().__init__()
        self.db_manager = DatabaseManager()  # DatabaseManager instance
        self.setWindowTitle("Stok Yönetimi")
        self.setGeometry(100, 100, 800, 600)
        self.init_ui()

    def init_ui(self):
        self.layout = QVBoxLayout()

        # Ürün Ekleme Formu
        self.form_layout = QFormLayout()
        self.product_name = QLineEdit()
        self.product_price = QLineEdit()
        self.product_quant = QLineEdit()
        self.product_last_use = QLineEdit()
        self.product_type = QComboBox()
        self.product_type.addItems(["Genel", "İlaç", "OTC"])
        self.product_type.currentTextChanged.connect(self.toggle_additional_fields)

        self.active_sub_input = QLineEdit()  # İlaç için aktif madde
        self.drug_type_input = QLineEdit()  # İlaç tipi
        self.discount_input = QLineEdit()  # OTC için indirim

        self.active_sub_input.hide()
        self.drug_type_input.hide()
        self.discount_input.hide()

        self.form_layout.addRow("Ürün Adı:", self.product_name)
        self.form_layout.addRow("Fiyat:", self.product_price)
        self.form_layout.addRow("Miktar:", self.product_quant)
        self.form_layout.addRow("Son Kullanım Tarihi:", self.product_last_use)
        self.form_layout.addRow("Türü:", self.product_type)

        self.form_layout.addRow("Aktif Madde:", self.active_sub_input)
        self.form_layout.addRow("İlaç Tipi:", self.drug_type_input)
        self.form_layout.addRow("İndirim (%):", self.discount_input)

        self.add_product_button = QPushButton("Ürün Ekle")
        self.add_product_button.clicked.connect(self.add_product)
        self.form_layout.addRow(self.add_product_button)

        self.layout.addLayout(self.form_layout)

        # Ürün Listesi
        self.product_table = QTableWidget()
        self.product_table.setColumnCount(5)
        self.product_table.setHorizontalHeaderLabels(["ID", "Adı", "Fiyat", "Miktar", "SKT"])
        self.update_product_list()

        self.layout.addWidget(self.product_table)

        # Sipariş Ver Butonu
        self.order_product_button = QPushButton("Sipariş Ver")
        self.order_product_button.clicked.connect(self.order_product)
        self.layout.addWidget(self.order_product_button)

        # Ürün Silme
        self.delete_product_button = QPushButton("Ürün Sil")
        self.delete_product_button.clicked.connect(self.delete_selected_product)
        self.layout.addWidget(self.delete_product_button)

        self.setLayout(self.layout)

    def toggle_additional_fields(self):
        """İlaç veya OTC seçildiğinde ilgili alanları göster/gizle."""
        type_ = self.product_type.currentText()
        if type_ == "İlaç":
            self.active_sub_input.show()
            self.drug_type_input.show()
            self.discount_input.hide()
        elif type_ == "OTC":
            self.active_sub_input.hide()
            self.drug_type_input.hide()
            self.discount_input.show()
        else:
            self.active_sub_input.hide()
            self.drug_type_input.hide()
            self.discount_input.hide()

    def add_product(self):
        """Ürün eklemeden önce doğrulama yapar ve `Product` nesnesi kullanır."""
        name = self.product_name.text().strip()
        price_text = self.product_price.text().strip()
        quant_text = self.product_quant.text().strip()
        last_use = self.product_last_use.text().strip()
        type_ = self.product_type.currentText()

        if not name or not price_text or not quant_text or not last_use:
            QMessageBox.warning(self, "Hata", "Lütfen tüm alanları doldurun.")
            return

        try:
            price = float(price_text)
            quant = int(quant_text)
        except ValueError:
            QMessageBox.warning(self, "Hata", "Fiyat ve miktar sayı olmalıdır.")
            return

        if type_ == "İlaç":
            active_sub = self.active_sub_input.text().strip()
            drug_type = self.drug_type_input.text().strip()
            if not active_sub or not drug_type:
                QMessageBox.warning(self, "Hata", "Lütfen ilaç için gerekli tüm alanları doldurun.")
                return
            product = Drug(None, name, price, quant, last_use, drug_type, active_sub)
            prod=Product(None,name,price,quant,last_use)
        elif type_ == "OTC":
            discount_text = self.discount_input.text().strip()
            try:
                discount = float(discount_text)
            except ValueError:
                QMessageBox.warning(self, "Hata", "İndirim bir sayı olmalıdır.")
                return
            product = OvertheCounter(None, name, price, quant, last_use, discount)
            prod=Product(None,name,price,quant,last_use)
        else:
            product = Product(None, name, price, quant, last_use)
            

        product.save_to_db(self.db_manager)
        prod.save_to_db(self.db_manager)
        QMessageBox.information(self, "Başarılı", f"{type_} başarıyla eklendi.")
        self.clear_inputs()
        self.update_product_list()


    def order_product(self):
        """Seçilen ürüne sipariş verir ve miktarını günceller."""
        row = self.product_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Seçim Hatası", "Lütfen bir ürün seçin.")
            return

        product_id = int(self.product_table.item(row, 0).text())
        product = self.db_manager.get_product_by_id(product_id)

        if not product:
            QMessageBox.warning(self, "Hata", "Ürün bulunamadı.")
            return

        try:
            order_quantity, ok = QInputDialog.getInt(self, "Sipariş Miktarı", "Sipariş edilecek miktarı girin:", min=1)
            if not ok:
                return
        except ValueError:
            QMessageBox.warning(self, "Hata", "Geçersiz miktar girdiniz.")
            return

        new_quantity = product.quant + order_quantity
        self.db_manager.update_product(product_id, new_quantity)
        QMessageBox.information(self, "Sipariş Başarılı", f"{order_quantity} adet {product.name} eklendi.")
        self.update_product_list()

    def clear_inputs(self):
        """Tüm form girişlerini temizler."""
        self.product_name.clear()
        self.product_price.clear()
        self.product_quant.clear()
        self.product_last_use.clear()
        self.active_sub_input.clear()
        self.drug_type_input.clear()
        self.discount_input.clear()

    def update_product_list(self):
        # Ürünleri veritabanından alıp tabloyu günceller
        products = self.db_manager.get_all_products() 
        self.product_table.setRowCount(0)  # Tablodaki eski verileri temizle
        for product in products:
            row_position = self.product_table.rowCount()
            self.product_table.insertRow(row_position)
            self.product_table.setItem(row_position, 0, QTableWidgetItem(str(product.id)))
            self.product_table.setItem(row_position, 1, QTableWidgetItem(product.name))
            self.product_table.setItem(row_position, 2, QTableWidgetItem(str(product.price)))
            self.product_table.setItem(row_position, 3, QTableWidgetItem(str(product.quant)))
            self.product_table.setItem(row_position, 4, QTableWidgetItem(product.last_use))

    def delete_selected_product(self):
        row = self.product_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Seçim Hatası", "Lütfen bir ürün seçin.")
            return

        # Ürünün ismini al
        product_name = self.product_table.item(row, 1).text()  # ID değil, ismi 1. sütunda alıyoruz.

        # Ürünü adıyla sil
        if self.db_manager.delete_product_by_name(product_name):
            QMessageBox.information(self, "Başarılı", "Ürün başarıyla silindi.")
        else:
            QMessageBox.warning(self, "Hata", "Ürün silinemedi.")
        
        self.update_product_list()

    def closeEvent(self, event):
        self.db_manager.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StockManagement()
    window.show()
    sys.exit(app.exec_())
