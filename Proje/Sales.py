from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QLineEdit, QPushButton, QMessageBox
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from DatabaseManager import DatabaseManager

class Sales(QWidget):
    def __init__(self):
        super().__init__()

        # Database manager'ı başlat
        self.db_manager = DatabaseManager()

        # Arayüzü başlat
        self.init_ui()

    def init_ui(self):
        # Başlık ve layout
        layout = QVBoxLayout(self)

        label = QLabel("Satış Sayfası")
        label.setFont(QFont("Arial", 22))
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("color: #2c3e50;")
        layout.addWidget(label)

        # Ürün arama alanı
        self.search_label = QLabel("Ürün Ara:")
        self.search_label.setFont(QFont("Arial", 12))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Ürün adı ile ara...")
        self.search_input.textChanged.connect(self.update_table)  # Arama yapıldığında tabloyu güncelle
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
                border: 1px solid #ccc;
            }
        """)
        layout.addWidget(self.search_label)
        layout.addWidget(self.search_input)

        # Tabloyu hazırlıyoruz
        self.table = QTableWidget(self)
        self.table.setRowCount(0)  # Başlangıçta satır yok
        self.table.setColumnCount(5)  # Ürün ID, ürün adı, stok, fiyat, satış yap
        self.table.setHorizontalHeaderLabels(["Ürün ID", "Ürün Adı", "Stok", "Fiyat", "Satış Yap"])
        self.table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #ccc;
                gridline-color: #ddd;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 10px;
            }
        """)
        layout.addWidget(self.table)

        # Satış yap butonu
        self.sell_button = QPushButton("Satış Yap", self)
        self.sell_button.setFont(QFont("Arial", 12))
        self.sell_button.setStyleSheet("""
            QPushButton {
                background-color: #1abc9c;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #16a085;
            }
        """)
        self.sell_button.clicked.connect(self.sell_product)
        layout.addWidget(self.sell_button)

        # Satış Adeti ve Toplam Fiyat
        self.quantity_label = QLabel("Satılacak Adet:")
        self.quantity_label.setFont(QFont("Arial", 12))
        self.quantity_input = QLineEdit()
        self.quantity_input.setPlaceholderText("Adet giriniz")
        self.quantity_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
                border: 1px solid #ccc;
            }
        """)
        self.total_price_label = QLabel("Toplam Fiyat: ")
        self.total_price_label.setFont(QFont("Arial", 12))
        self.total_price_label.setStyleSheet("color: #2c3e50;")

        layout.addWidget(self.quantity_label)
        layout.addWidget(self.quantity_input)
        layout.addWidget(self.total_price_label)

        # Tabloyu güncelle
        self.update_table()

    def update_table(self):
        # Tabloyu veritabanındaki ürünlerle doldur
        self.table.setRowCount(0)  # Tabloyu sıfırla
        search_query = self.search_input.text().lower()

        # Ürünleri al ve tabloyu oluştur
        products = self.db_manager.get_all_products()
        for product in products:
            if search_query in product.name.lower():  # Arama filtresi
                row_position = self.table.rowCount()
                self.table.insertRow(row_position)
                self.table.setItem(row_position, 0, QTableWidgetItem(str(product.id)))  # Ürün ID
                self.table.setItem(row_position, 1, QTableWidgetItem(product.name))  # Ürün adı
                self.table.setItem(row_position, 2, QTableWidgetItem(str(product.quant)))  # Stok
                self.table.setItem(row_position, 3, QTableWidgetItem(str(product.price)))  # Fiyat

                sell_button = QPushButton("Satış Yap", self)
                sell_button.clicked.connect(lambda state, row=row_position: self.on_sell_click(row))
                sell_button.setStyleSheet("""
                    QPushButton {
                        background-color: #2ecc71;
                        color: white;
                        border: none;
                        border-radius: 5px;
                        padding: 8px;
                    }
                    QPushButton:hover {
                        background-color: #27ae60;
                    }
                """)
                self.table.setCellWidget(row_position, 4, sell_button)

    def on_sell_click(self, row):
        # Kullanıcıdan alınan değeri kontrol et
        text = self.quantity_input.text()
        if not text.strip():  # Eğer boş bırakılmışsa
            QMessageBox.warning(self, "Hata", "Lütfen bir miktar girin!")
            return

        try:
            quantity = int(text)
            if quantity <= 0:
                raise ValueError("Sıfır veya negatif değer giremezsiniz.")
        except ValueError:
            QMessageBox.warning(self, "Hata", "Geçerli bir sayı giriniz!")
            return

        # Satış işlemi
        product_id = int(self.table.item(row, 0).text())  # Ürün ID
        product_name = self.table.item(row, 1).text()  # Ürün adı
        stock = int(self.table.item(row, 2).text())  # Stok
        product_price = float(self.table.item(row, 3).text())  # Fiyat

        if quantity > stock:
            QMessageBox.warning(self, "Hata", "Yetersiz stok!")
            return

        total_price = product_price * quantity

        # Veritabanı işlemleri
        self.db_manager.record_sale(product_id, product_name, quantity, total_price)  # Satışı kaydet
        self.db_manager.reduce_stock(product_id, quantity)  # Stoku güncelle

        # Kullanıcıya bilgi ver ve tabloyu güncelle
        self.total_price_label.setText(f"Toplam Fiyat: {total_price} TL")
        QMessageBox.information(self, "Başarılı", f"{quantity} adet {product_name} satıldı!")
        self.update_table()

    def sell_product(self):
        # Ürünlerin satışı için butona basıldığında
        selected_row = self.table.currentRow()
        if selected_row >= 0:
            self.on_sell_click(selected_row)
        else:
            QMessageBox.warning(self, "Hata", "Lütfen bir ürün seçin!")

    def resizeEvent(self, event):
        """Pencere boyutunun değişmesi ile tabloyu yeniden boyutlandırma"""
        super().resizeEvent(event)
        width = self.width()  # Yeni pencere genişliği
        # Tabloyu pencerenin genişliğine göre ayarla
        self.table.setColumnWidth(0, width // 10)  # Ürün ID
        self.table.setColumnWidth(1, width // 3)   # Ürün Adı
        self.table.setColumnWidth(2, width // 6)   # Stok
        self.table.setColumnWidth(3, width // 6)   # Fiyat
        self.table.setColumnWidth(4, width // 6)   # Satış Yap Butonu
