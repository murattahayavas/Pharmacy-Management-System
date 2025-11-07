from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
import LoginScreen  

class OpeningScreen(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Eczane Yönetim Sistemi")
        self.showFullScreen()  # Tam ekran başlat

        # Merkezi widget ve düzen
        central_widget = QWidget(self)
        layout = QVBoxLayout(central_widget)

        # Hoşgeldiniz mesajı
        welcome_label = QLabel("Eczane Yönetim Sistemine Hoş Geldiniz!")
        welcome_label.setAlignment(Qt.AlignCenter)
        welcome_label.setFont(QFont("Arial", 24))  # Büyük yazı tipi boyutu
        layout.addWidget(welcome_label)

        # Başlat butonu
        self.start_button = QPushButton("Başlat")
        self.start_button.setFont(QFont("Arial", 18))
        self.start_button.setCursor(Qt.PointingHandCursor)
        self.start_button.clicked.connect(self.start_application)
        layout.addWidget(self.start_button)

        layout.setAlignment(self.start_button,Qt.AlignHCenter)

        # Merkezi widget'i ayarla
        self.setCentralWidget(central_widget)

        # Dinamik boyutlandırma için QTimer
        self.resize_timer = QTimer(self)
        self.resize_timer.timeout.connect(self.adjust_button_size)
        self.resize_timer.start(100)  # 100 ms aralıklarla çalışır

    def adjust_button_size(self):
        """Buton boyutunu ekran boyutuna göre ayarla."""
        window_width = self.width()
        window_height = self.height()

        # Buton genişliği ve yüksekliği ekranın %20'si olacak şekilde ayarlanır
        button_width = int(window_width * 0.2)
        button_height = int(window_height * 0.1)
        self.start_button.setFixedSize(button_width, button_height)

    def start_application(self):
        print("Uygulama başlatılıyor...")
        self.login_screen =LoginScreen.LoginScreen()  # Yeni giriş ekranını oluştur
        self.login_screen.show()  # Giriş ekranını göster
        self.close()  # Açılış ekranını kapat


# Ana uygulama
if __name__ == "__main__":
    app = QApplication([])
    opening_screen = OpeningScreen()
    opening_screen.show()
    app.exec_()
