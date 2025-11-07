# Exit.py
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication

class Exit(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("Uygulamadan Çıkmak İstediğinize Emin Misiniz?")
        label.setFont(QFont("Arial", 18))
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)

        exit_button = QPushButton("Çıkış Yap")
        exit_button.setFont(QFont("Arial", 14))
        exit_button.setStyleSheet("background-color: red; color: white;")
        exit_button.clicked.connect(self.exit_app)
        layout.addWidget(exit_button)

    def exit_app(self):
        QApplication.quit()  # Uygulamayı kapat
