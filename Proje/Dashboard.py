import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QWidget, QStackedWidget, QGridLayout
)
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtCore import Qt
from DatabaseManager import DatabaseManager

class Dashboard(QWidget):
    def __init__(self):
        super().__init__()

        self.db = DatabaseManager()

        # Ana layout
        layout = QVBoxLayout(self)

        # Grid layout kullanarak kartları düzenle
        grid_layout = QGridLayout()

        grid_layout.setSpacing(20)  # Kartlar arasındaki boşluk (hem yatay hem düşey)

        # Veritabanından verileri al
        product_num = self.db.get_unique_product_count()
        drug_num =self.db.get_unique_drug_count()
        otc_num = self.db.get_unique_otc_count()
        short_stock = self.db.count_low_stock_drugs()
        daily_sale = self.db.get_daily_sales_count()
        soon_expire = self.db.count_approaching_low_stock()
        print("günük satış: ",daily_sale)

        # Kartlar
        cards = [
            ("Ürünler", product_num, Qt.green),
            ("İlaçlar", drug_num, Qt.blue),
            ("Over the Counter", otc_num, Qt.darkGreen),
            ("Stoğu Azalanlar", short_stock, Qt.red),
            ("Günlük Satış", daily_sale, Qt.magenta),
            ("STK Yaklaşanlar", soon_expire, Qt.cyan),
        ]

        # Kartları grid_layout'a ekle
        for row, (title, value, color) in enumerate(cards):
            card = self.create_card(title, value, color)
            grid_layout.addWidget(card, row // 3, row % 3)  # Her 3. kartı yeni satıra yerleştir

        layout.addLayout(grid_layout)
        layout.addStretch()

    def create_card(self, title, value, color):
        """Gösterge kartı oluşturur."""
        card = QWidget()
        card_layout = QVBoxLayout(card)
        qcolor = QColor(color)

        # Başlık
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 12))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: white; border: none;")  # Yazı rengi beyaz

        # Değer
        value_label = QLabel(str(value))
        value_label.setFont(QFont("Arial", 24))
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet("color: white; border: none;")  # Yazı rengi beyaz

        card_layout.addWidget(title_label)
        card_layout.addWidget(value_label)

        # Kartın arka plan rengini, metin renginin rengiyle yapıyoruz
        card.setStyleSheet(f"""
            background-color: {qcolor.name()};  /* Kart arka planı metin renginin rengiyle */
            border: 1px solid lightgray;
            border-radius: 0px;
        """)

        card.setFixedSize(300, 100)

        return card
