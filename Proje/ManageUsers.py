from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout, QLineEdit, QFormLayout, QMessageBox
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from DatabaseManager import DatabaseManager
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout, QLineEdit, QFormLayout, QMessageBox
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from DatabaseManager import DatabaseManager
from User import User, Manager, Pharmacist, Intern

class ManageUsers(QWidget):
    def __init__(self, current_user):
        super().__init__()

        self.current_user = current_user
        self.setWindowTitle("Kullanıcıları Yönet")
        self.setGeometry(100, 100, 800, 600)

        # Veritabanı yöneticisi nesnesi
        self.db_manager = DatabaseManager()

        layout = QVBoxLayout(self)


        # Başlık
        label = QLabel("Kullanıcıları Yönet")
        label.setFont(QFont("Arial", 18))
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)

        # Kullanıcı Listesi Tablosu
        self.user_table = QTableWidget()
        self.user_table.setColumnCount(4)  # ID, Ad, Rol, Rapor Görüntüleme (Yetkiler sütunu kaldırıldı)
        self.user_table.setHorizontalHeaderLabels(["ID", "Ad", "Rol", "Rapor Görüntüleme"])
        self.update_user_list()

        layout.addWidget(self.user_table)

        # Kullanıcı Ekleme Formu
        self.add_user_form_layout = QFormLayout()
        self.user_name_input = QLineEdit()
        self.user_password_input = QLineEdit()
        self.user_role_input = QLineEdit("Intern")  # Varsayılan olarak 'Intern' rolü
        self.can_view_reports_input = QLineEdit("False")  # Varsayılan olarak 'False' değerini alacak

        self.add_user_form_layout.addRow("Ad:", self.user_name_input)
        self.add_user_form_layout.addRow("Şifre:", self.user_password_input)
        self.add_user_form_layout.addRow("Rol:", self.user_role_input)
        self.add_user_form_layout.addRow("Rapor Görüntüleme (True/False):", self.can_view_reports_input)

        self.add_user_button = QPushButton("Kullanıcı Ekle")
        self.add_user_button.clicked.connect(self.add_user)
        self.add_user_form_layout.addRow(self.add_user_button)

        layout.addLayout(self.add_user_form_layout)

        # Kullanıcı Silme Butonu
        self.delete_user_button = QPushButton("Seçili Kullanıcıyı Sil")
        self.delete_user_button.clicked.connect(self.delete_selected_user)
        layout.addWidget(self.delete_user_button)

        self.setLayout(layout)

    def update_user_list(self):
        # Kullanıcıları veritabanından alıp tabloyu günceller
        users = self.db_manager.get_all_users()  # Veritabanındaki tüm kullanıcıları al
        self.user_table.setRowCount(0)  # Tablodaki eski verileri temizle

        # Kullanıcıları User nesnelerine dönüştür
        user_objects = [User.create_user(user["id"], user["name"], user["role"], user["can_view_reports"]) for user in users]

        for user in user_objects:
            row_position = self.user_table.rowCount()
            self.user_table.insertRow(row_position)
            self.user_table.setItem(row_position, 0, QTableWidgetItem(str(user.getId())))
            self.user_table.setItem(row_position, 1, QTableWidgetItem(user.getName()))
            self.user_table.setItem(row_position, 2, QTableWidgetItem(user.getRole()))
            self.user_table.setItem(row_position, 3, QTableWidgetItem("Evet" if user.can_view_reports() else "Hayır"))

    def add_user(self):
        # Kullanıcı ekleme işlemi
        name = self.user_name_input.text().capitalize()
        password = self.user_password_input.text()
        role = self.user_role_input.text()
        can_view_reports = self.can_view_reports_input.text().lower() == 'true'

        if not name or not password or not role:
            QMessageBox.warning(self, "Hata", "Lütfen tüm alanları doldurun.")
            return

        # Kullanıcıyı veritabanına ekle
        self.db_manager.add_user(name, password, role, can_view_reports)
        QMessageBox.information(self, "Başarılı", "Kullanıcı başarıyla eklendi.")
        self.update_user_list()

    def delete_selected_user(self):
        row = self.user_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Seçim Hatası", "Lütfen bir kullanıcı seçin.")
            return

        user_id = int(self.user_table.item(row, 0).text())

        # Silme işlemi öncesinde onay kutusu
        confirmation = QMessageBox.question(
            self,
            "Kullanıcı Sil",
            "Bu kullanıcıyı silmek istediğinizden emin misiniz?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if confirmation == QMessageBox.Yes:
            success = self.db_manager.delete_user(user_id)  # Kullanıcıyı veritabanından sil
            if success:
                QMessageBox.information(self, "Başarılı", "Kullanıcı başarıyla silindi.")
                self.update_user_list()  # Güncel verileri çek
            else:
                QMessageBox.warning(self, "Hata", "Kullanıcı silinemedi. Lütfen tekrar deneyin.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ManageUsers()  # ManageUsers sayfasını başlatıyoruz
    window.show()
    sys.exit(app.exec_())  # Uygulamanın çalışmasını başlatıyoruz