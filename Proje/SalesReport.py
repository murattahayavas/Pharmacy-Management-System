from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QHeaderView
from DatabaseManager import DatabaseManager

class SalesReports(QWidget):
    def __init__(self):
        super().__init__()

        # Veritabanı yöneticisini başlat
        self.db_manager = DatabaseManager()

        self.setWindowTitle("Satış Raporları")
        self.setGeometry(100, 100, 900, 600)  # Pencere boyutunu biraz daha büyük yapalım

        layout = QVBoxLayout(self)

        # Başlık etiketi
        label = QLabel("Satış Raporları Sayfası")
        label.setFont(QFont("Arial", 20))
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("color: #333;")  # Başlık rengini ayarlıyoruz
        layout.addWidget(label)

        # Satışları göstermek için bir tablo ekleyelim
        self.sales_table = QTableWidget(self)
        self.sales_table.setColumnCount(5)
        self.sales_table.setHorizontalHeaderLabels(["ID", "Ürün Adı", "Satılan Miktar", "Toplam Fiyat", "Tarih"])

        # Tabloyu daha şık hale getirmek için bazı stil ayarları
        self.sales_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #ccc;
                border-radius: 5px;
                background-color: #f9f9f9;
            }
            QHeaderView::section {
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                padding: 5px;
                font-size: 14px;
            }
            QTableWidget::item {
                padding: 8px;
                font-size: 14px;
            }
            QTableWidget::item:selected {
                background-color: #4CAF50;
                color: white;
            }
        """)

        # Tablo başlıklarının hizalanması
        self.sales_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.sales_table.verticalHeader().setVisible(False)

        layout.addWidget(self.sales_table)

        self.setLayout(layout)

        # Pencere açıldığında otomatik olarak satış verilerini yükle
        self.load_sales_data()

    def load_sales_data(self):
        """Veritabanından satışları al ve tabloya yükle"""
        # Satış verilerini veritabanından al
        sales = self.db_manager.get_sales()

        # Tabloyu temizle
        self.sales_table.setRowCount(0)

        # Satış verilerini tabloya ekle
        for sale in sales:
            row_position = self.sales_table.rowCount()
            self.sales_table.insertRow(row_position)
            self.sales_table.setItem(row_position, 0, QTableWidgetItem(str(sale[0])))  # ID
            self.sales_table.setItem(row_position, 1, QTableWidgetItem(sale[2]))  # Ürün Adı
            self.sales_table.setItem(row_position, 2, QTableWidgetItem(str(sale[3])))  # Satılan Miktar
            self.sales_table.setItem(row_position, 3, QTableWidgetItem(str(sale[4])))  # Toplam Fiyat
            self.sales_table.setItem(row_position, 4, QTableWidgetItem(sale[5]))  # Tarih

    def closeEvent(self, event):
        """Pencere kapandığında veritabanı bağlantısını kapat"""
        self.db_manager.close()


# Ana Uygulama Başlatıcı
def main():
    from PyQt5.QtWidgets import QApplication

    app = QApplication([])
    window = SalesReports()
    window.show()
    app.exec_()

if __name__ == "__main__":
    main()
