from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget,QScrollArea, QTableWidgetItem, QLineEdit, QPushButton, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from Product import Product,Drug,OvertheCounter

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QLabel, QScrollArea
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class ItemsData(QWidget):
    def __init__(self, items):
        super().__init__()
        self.items = items
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Başlık
        self.title_label = QLabel("Ürün Bilgileri")
        self.title_label.setFont(QFont("Arial", 24, QFont.Bold))
        self.title_label.setStyleSheet("""
            color: #ffffff;
            background-color: #FF5722;
            padding: 15px;
            border-radius: 10px;
        """)
        self.title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title_label)

        # Tabloyu hazırlıyoruz
        self.table = QTableWidget(self)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #fafafa;
                border-radius: 10px;
                padding: 10px;
                border: 1px solid #FF5722;
            }
            QTableWidget::item {
                padding: 10px;
            }
            QHeaderView::section {
                background-color: #FF5722;
                color: white;
                padding: 5px;
                font-size: 14px;
            }
            QTableWidget::item:selected {
                background-color: #FF9800;
            }
        """)

        # ScrollArea ekleyerek tabloyu içine yerleştiriyoruz
        scroll_area = QScrollArea()
        scroll_area.setWidget(self.table)
        scroll_area.setWidgetResizable(True)  # Tabloyu pencereye göre büyütmek için
        layout.addWidget(scroll_area)

        # Layout'u ayarla
        self.setLayout(layout)

        # Tabloyu doğru şekilde güncelle
        self.update_table()  # Veriye göre tabloyu düzenle

    def setup_product_table(self):
        """Product türündeki veriler için tabloyu hazırlar."""
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Price", "Quantity", "Last Use"])

        for row_idx, item in enumerate(self.items):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(item.getId())))
            self.table.setItem(row_idx, 1, QTableWidgetItem(item.getName()))
            self.table.setItem(row_idx, 2, QTableWidgetItem(f"{item.getPrice():.2f}"))
            self.table.setItem(row_idx, 3, QTableWidgetItem(str(item.getQuant())))
            self.table.setItem(row_idx, 4, QTableWidgetItem(item.getLast_use()))

    def setup_drug_table(self):
        """Drug türündeki veriler için tabloyu hazırlar."""
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Price", "Quantity", "Last Use", "Type", "Active Substance"])

        for row_idx, item in enumerate(self.items):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(item.getId())))
            self.table.setItem(row_idx, 1, QTableWidgetItem(item.getName()))
            self.table.setItem(row_idx, 2, QTableWidgetItem(f"{item.getPrice():.2f}"))
            self.table.setItem(row_idx, 3, QTableWidgetItem(str(item.getQuant())))
            self.table.setItem(row_idx, 4, QTableWidgetItem(item.getLast_use()))
            self.table.setItem(row_idx, 5, QTableWidgetItem(item.getType()))  # Type sütunu
            self.table.setItem(row_idx, 6, QTableWidgetItem(item.getActSub()))  # Active Substance sütunu

    def setup_otc_table(self):
        """OvertheCounter türündeki veriler için tabloyu hazırlar."""
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Price", "Quantity", "Last Use", "Discount"])

        for row_idx, item in enumerate(self.items):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(item.getId())))
            self.table.setItem(row_idx, 1, QTableWidgetItem(item.getName()))
            self.table.setItem(row_idx, 2, QTableWidgetItem(f"{item.getPrice():.2f}"))
            self.table.setItem(row_idx, 3, QTableWidgetItem(str(item.getQuant())))
            self.table.setItem(row_idx, 4, QTableWidgetItem(item.getLast_use()))
            self.table.setItem(row_idx, 5, QTableWidgetItem(f"{item.getDiscount():.2f}"))

    def resizeEvent(self, event):
        """Pencere boyutu değiştikçe tabloyu yeniden boyutlandır."""
        super().resizeEvent(event)
        
        # Tabloyu pencere boyutuna göre ayarla
        self.table.setRowCount(len(self.items))  # Satır sayısını ürün sayısına göre ayarlıyoruz
        self.table.resizeColumnsToContents()  # Sütun genişliklerini içeriklerine göre ayarla
    

    def update_table(self):
        # Tabloyu sıfırla
        self.table.setRowCount(0)  # Satırları sıfırla
        self.table.setColumnCount(0)  # Sütunları sıfırla
        self.table.setHorizontalHeaderLabels([])  # Başlıkları sıfırla

        # Yeni tabloyu oluştur
        if isinstance(self.items[0], Product):
            self.setup_product_table()
        elif isinstance(self.items[0], Drug):
            self.setup_drug_table()
        elif isinstance(self.items[0], OvertheCounter):
            self.setup_otc_table()
