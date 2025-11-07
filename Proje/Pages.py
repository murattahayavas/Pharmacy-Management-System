# Pages.py
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from DatabaseManager  import DatabaseManager
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QWidget, QStackedWidget,QMessageBox
)
from PyQt5.QtCore import QTimer

from Dashboard import Dashboard  # Dashboard sayfasını import etmelisiniz
from DatabaseManager import DatabaseManager  # Veritabanı işlemleri için DatabaseManager import edilmelidir
from Dashboard import Dashboard  # Dashboard sayfası
from ItemsData import ItemsData  # Ürünler
from ManageUsers import ManageUsers  # Kullanıcılar
from StockManagement import StockManagement  # Stok Yönetimi
from SalesReport import SalesReports  # Satış Raporları
from Sales import Sales  # Satış
from Exit import Exit  # Çıkış

# Dashboard Sayfası
class Pages(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.setWindowTitle("Eczane Yönetim Sistemi")
        self.setGeometry(100, 100, 1200, 800)
        self.showFullScreen()  # Tam ekran başlat


        self.user = user
        self.db = DatabaseManager()

        # Sayfalar
        self.sales_page = Sales()
        self.sales_reports_page = SalesReports()
        self.user_manage_page = ManageUsers(self.user)
        self.stock_manage_page = StockManagement()

        # Ana widget ve layout
        main_widget = QWidget()
        main_layout = QHBoxLayout(main_widget)

        # Sol menü
        self.sidebar = self.create_sidebar()

        # Sağ içerik alanı (StackedWidget ile sayfaları değiştireceğiz)
        self.content_area = QStackedWidget()

        self.dashboard_page = Dashboard()
        self.content_area.addWidget(self.dashboard_page)  # İlk sayfa Dashboard olacak

        self.content_area.addWidget(self.sales_page)  # Sales sayfası
        self.content_area.addWidget(self.sales_reports_page)  #
        self.content_area.addWidget(self.user_manage_page)
        self.content_area.addWidget(self.stock_manage_page)

        # Layout'a ekle
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.content_area)

        # Oran ayarla
        main_layout.setStretch(0, 1)  # Sidebar genişlik oranı
        main_layout.setStretch(1, 4)  # İçerik genişlik oranı

        self.setCentralWidget(main_widget)

        self.submenu_buttons = []

    def create_sidebar(self):
        sidebar = QWidget()
        sidebar_layout = QVBoxLayout(sidebar)

        # Sidebar arka plan rengi
        sidebar.setStyleSheet("background-color: #2c3e50;")

        # Kullanıcı adı
        user_label = QLabel(self.user.getName())
        user_label.setFont(QFont("Arial", 10))
        user_label.setAlignment(Qt.AlignCenter)
        user_label.setStyleSheet("color: white;")  # Yazı rengi
        sidebar_layout.addWidget(user_label)

        # Menü butonları
        buttons = [
            ("Gösterge Paneli", self.show_dashboard),
            ("Kullanıcıları Yönet", self.show_manage_users),
            ("Stok Yönetimi", self.show_stock_manager),
            ("Satış Raporları", self.show_sales_reports_page),
            ("Satış", self.show_sales_page),
            ("Ürünler", self.show_items),  # Items'e tıkladığında show_items çağrılacak
            ("Çıkış", self.close)
        ]

        for text, callback in buttons:
            btn = QPushButton(text)
            btn.setFont(QFont("Arial", 12))
            btn.setFixedHeight(50)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #34495e;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    margin: 5px 10px; 
                    cursor: hand; 
                }
                QPushButton:hover {
                    background-color: #1abc9c;
                }
            """)
            btn.clicked.connect(callback)
            sidebar_layout.addWidget(btn)

        # Alt boşluk
        sidebar_layout.addStretch()

        return sidebar

    def show_dashboard(self):
        """Gösterge ekranını göster."""
        self.content_area.setCurrentWidget(self.dashboard_page)

    def show_manage_users(self):
        """Kullanıcı yönetimini göster. Sadece Pharmacist ve Manager için erişilebilir."""
        if self.user.can_view_reports() is False:
            QMessageBox.warning(self, "Erişim Engellendi", "Bu sayfaya sadece Manager erişebilir.")
            return
        self.content_area.setCurrentWidget(self.user_manage_page)

    def show_stock_manager(self):
        """Stok yönetimini göster. Sadece Pharmacist ve Manager için erişilebilir."""
        self.content_area.setCurrentWidget(self.stock_manage_page)

    def show_sales_page(self):
        """Satış sayfasını göster. Sadece Pharmacist ve Manager için erişilebilir."""
        if self.user.getRole().lower() not in ["pharmacist", "manager"]:
            QMessageBox.warning(self, "Erişim Engellendi", "Bu sayfaya sadece Pharmacist ve Manager erişebilir.")
            return
        self.content_area.setCurrentWidget(self.sales_page)

    def show_sales_reports_page(self):
        """Satış raporları sayfasını göster. Sadece Manager için erişilebilir."""
        if self.user.can_view_reports() is False:
            QMessageBox.warning(self, "Erişim Engellendi", "Bu sayfaya sadece Manager erişebilir.")
            return
        self.content_area.setCurrentWidget(self.sales_reports_page)

    def show_items(self):
        """Items sayfasına tıkladığında 3 alt menüyü sırasıyla göster."""
        self.add_item_buttons()  # Alt menüleri ekle

    def add_item_buttons(self):
        """Alt menü butonlarını ekler."""
        if not self.submenu_buttons:  # Eğer alt menü butonları zaten eklenmemişse
            submenu_buttons = [
                ("Tüm Ürünler", lambda: self.show_item_page("Tüm Ürünler")),
                ("İlaçlar", lambda: self.show_item_page("İlaçlar")),
                ("Over The Counter", lambda: self.show_item_page("OTC"))
            ]
            for i, (text, callback) in enumerate(submenu_buttons):
                # Zamanlı ekleme işlemi
                QTimer.singleShot(i * 1000, lambda text=text, callback=callback: self.add_button_to_sidebar(text, callback))

    def add_button_to_sidebar(self, text, callback):
        """Bir butonu sidebar'a ekler."""
        btn = QPushButton(text)
        btn.setFont(QFont("Arial", 12))
        btn.setStyleSheet("""
            QPushButton {
                background-color: #34495e;
                color: white;
                border: none;
                border-radius: 5px;
                margin: 5px 10px;
                cursor: pointer;
            }
            QPushButton:hover {
                background-color: #1abc9c;
            }
        """)
        btn.clicked.connect(callback)
        self.sidebar.layout().insertWidget(len(self.sidebar.layout()) - 1, btn)  # Butonları alt kısma ekle

        # Butonları submenu_buttons listesine ekle
        self.submenu_buttons.append(btn)

    def show_item_page(self, category):
        """Alt menü butonuna tıklandığında ilgili sayfayı gösterir."""
        if category == "Tüm Ürünler":
            items = self.db.get_all_products()
        elif category == "İlaçlar":
            items = self.db.get_all_drugs()
        elif category == "OTC":
            items = self.db.get_all_otc()
        else:
            items = []

        if not items:  # Eğer hiç ürün yoksa, kullanıcıyı bilgilendir
            QMessageBox.information(self, "Bilgi", f"{category} kategorisinde ürün bulunmamaktadır.")
            return

        item_page = ItemsData(items)  # Yeni ItemsData sayfası oluşturuluyor

        if item_page not in [self.content_area.widget(i) for i in range(self.content_area.count())]:
            self.content_area.addWidget(item_page)  # Widget'ı QStackedWidget'a ekle

        self.content_area.setCurrentWidget(item_page)  # Sayfayı güncelle
