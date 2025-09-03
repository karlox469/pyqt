from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt

class CategoryPage(QWidget):
    def __init__(self, username, category):
        super().__init__()
        self.username = username
        self.category = category
        self.setWindowTitle(f"{username} - {category} Page")
        self.showMaximized()

        # Welcome label
        label = QLabel(f"Welcome, {username}!\nCategory: {category}")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("font-size: 24px;")

        # Logout button
        self.logout_button = QPushButton("Logout")
        self.logout_button.setFixedWidth(120)
        self.logout_button.clicked.connect(self.logout)
        self.logout_button.setStyleSheet("padding: 10px; border-radius: 8px; background-color: #0078D7; color: white;")

        vbox = QVBoxLayout()
        vbox.addStretch()
        vbox.addWidget(label)
        vbox.addWidget(self.logout_button, alignment=Qt.AlignCenter)
        vbox.addStretch()
        self.setLayout(vbox)

    def logout(self):
        self.close()  # Close user page
        from login_app.login import LoginApp
        self.login_window = LoginApp()
        self.login_window.show()

