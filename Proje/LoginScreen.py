import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QLineEdit, QPushButton, QVBoxLayout, 
    QWidget, QSpacerItem, QSizePolicy, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from DatabaseManager import DatabaseManager
from Pages import Pages
from User import User,Manager,Pharmacist,Intern


class LoginScreen(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.db = DatabaseManager()  # Veritabanı sınıfını başlatıyoruz
        self.db.create_tables()  # Tabloyu oluşturuyoruz (Eğer yoksa)
        self.current_user = None 


    def init_ui(self):
        self.setWindowTitle("Giriş Ekranı")
        self.showFullScreen()  # Tam ekran başlat

        # Merkezi widget ve düzen
        central_widget = QWidget(self)
        layout = QVBoxLayout(central_widget)
        layout.setAlignment(Qt.AlignCenter)  # Layout'u ortala

        # Başlık
        title_label = QLabel("Eczane Yönetim Sistemi")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont("Arial", 18))
        layout.addWidget(title_label)

        # Spacer item (Başlık ve form arasındaki boşluk)
        spacer1 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)
        layout.addItem(spacer1)

        # Kullanıcı adı giriş alanı
        self.username_label = QLabel("Kullanıcı Adı:")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Kullanıcı adınızı girin")
        self.username_input.setFixedWidth(400)
        self.username_input.setFixedHeight(50)
        self.username_input.setAlignment(Qt.AlignCenter)  # Ortala
        layout.addWidget(self.username_label, alignment=Qt.AlignCenter)  # Etiketi de ortala
        layout.addWidget(self.username_input)

        # Şifre giriş alanı
        self.password_label = QLabel("Şifre:")
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)  # Şifreyi gizlemek için
        self.password_input.setPlaceholderText("Şifrenizi girin")
        self.password_input.setFixedWidth(400)
        self.password_input.setFixedHeight(50)
        self.password_input.setAlignment(Qt.AlignCenter)  # Ortala
        layout.addWidget(self.password_label, alignment=Qt.AlignCenter)  # Etiketi de ortala
        layout.addWidget(self.password_input)

        # Giriş butonu
        self.login_button = QPushButton("Giriş Yap")
        self.login_button.setFont(QFont("Arial", 14))
        self.login_button.clicked.connect(self.handle_login)
        self.login_button.setFixedWidth(300)
        layout.addWidget(self.login_button)

        # Spacer item (Form ve alt kısımdaki boşluk)
        spacer2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)
        layout.addItem(spacer2)

        # Merkezi widget'i ayarla
        self.setCentralWidget(central_widget)

    def handle_login(self):
        """Kullanıcı girişini kontrol et."""
        username = self.username_input.text().capitalize()
        password = self.password_input.text()

        user = self.db.authenticate_user(username, password)
        

        if user:
        # Burada kullanıcı tipi belirleniyor
            if user['role'] == 'Manager':
                self.current_user = Manager(user_id=user['id'], name=user['name'], role=user['role'],can_view_reports=user['can_view_reports'])
                print("Giriş başarılı!")
                self.open_main_ui()
            elif user['role'] =='Pharmacist':
                self.current_user = Pharmacist(user_id=user['id'], name=user['name'], role=user['role'],can_view_reports=user['can_view_reports'])
                print("Giriş başarılı!")
                self.open_main_ui()
            elif user['role'] =='Intern':
                self.current_user = Intern(user_id=user['id'], name=user['name'], role=user['role'],can_view_reports=user['can_view_reports'])
                print("Giriş başarılı!")
                self.open_main_ui()
            
        
        else:
                self.show_error_message()

    def open_main_ui(self):
        """Başarılı giriş sonrası ana ekrana geçiş yap."""
        self.main_ui =Pages(self.current_user)  
        self.main_ui.show()  # Ana ekranı göster
        self.close()  # Giriş ekranını kapat

    def show_error_message(self):
        """Hatalı girişte hata mesajı göster."""
        QMessageBox.critical(
            self, "Hata", "Geçersiz kullanıcı adı veya şifre!", 
            QMessageBox.Ok
        )
        self.username_input.clear()  # Kullanıcı adı alanını temizle
        self.password_input.clear()  # Şifre alanını temizle


# Ana uygulama
if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_screen = LoginScreen()
    login_screen.show()
    sys.exit(app.exec_())
