from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt

class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.showMaximized()

        label = QLabel("Settings Page")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("font-size: 24px;")

        self.back_button = QPushButton("Back to Login")
        self.back_button.setFixedWidth(200)
        self.back_button.clicked.connect(self.back_to_login)
        self.back_button.setStyleSheet(
            "padding: 10px; border-radius: 8px; background-color: #0078D7; color: white;"
        )

        vbox = QVBoxLayout()
        vbox.addStretch()
        vbox.addWidget(label)
        vbox.addWidget(self.back_button, alignment=Qt.AlignCenter)
        vbox.addStretch()
        self.setLayout(vbox)

    def back_to_login(self):
        # Hide this page and show the login box again
        self.hide()
        if hasattr(self.parent(), 'login_box'):
            self.parent().login_box.show()
