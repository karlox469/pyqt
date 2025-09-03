import sys
import os
from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, 
    QVBoxLayout, QHBoxLayout, QFrame, QMessageBox, QComboBox, QApplication
)
from PyQt5.QtCore import Qt

# Import the credentials loader
from credentials.credentials_loader import load_credentials
from settings.settings import SettingsPage

# -------------------- Login UI --------------------
class LoginApp(QWidget):
    def __init__(self):
        super().__init__()

        # --- Load credentials ---
        self.credentials = load_credentials()

        # --- Window ---
        self.setWindowTitle("Home Screen - Login")
        self.showMaximized()

        # --- Login Box ---
        login_box = QFrame()
        login_box.setFixedSize(600, 300)
        login_box.setStyleSheet("background-color: lightgrey; border-radius: 15px; padding: 20px;")
        self.login_box = login_box 

        # --- Username + Category ---
        label_user = QLabel("Username:")
        self.input_user = QLineEdit()
        self.input_user.setStyleSheet("background-color: white; padding: 5px; border-radius: 5px;")

        label_category = QLabel("Category:")
        self.combo_user_type = QComboBox()
        self.combo_user_type.addItems(["Instructor", "Administrator", "Service Engineer"])
        self.combo_user_type.setFixedWidth(120)
        self.combo_user_type.setStyleSheet("background-color: white; padding: 3px; border-radius: 5px;")

        top_layout = QHBoxLayout()
        top_layout.addWidget(label_user)
        top_layout.addWidget(self.input_user, stretch=1)
        top_layout.addWidget(label_category)
        top_layout.addWidget(self.combo_user_type)

        # --- Password row ---
        label_pass = QLabel("Password:")
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.Password)
        self.input_pass.setStyleSheet("background-color: white; padding: 5px; border-radius: 5px;")

        hbox_password = QHBoxLayout()
        hbox_password.addWidget(label_pass)
        hbox_password.addWidget(self.input_pass, stretch=1)

        # --- Buttons: Login + Settings ---
        button_login = QPushButton("Login")
        button_login.setStyleSheet(
            "background-color: #0078D7; color: white; padding: 5px; border-radius: 8px;"
        )
        button_login.clicked.connect(self.check_login)

        button_settings = QPushButton("Settings")
        button_settings.setStyleSheet(
            "background-color: #5A5A5A; color: white; padding: 5px; border-radius: 8px;"
        )
        button_settings.setFixedWidth(120)
        button_settings.clicked.connect(self.open_settings)  

        # Horizontal layout for buttons
        hbox_buttons = QHBoxLayout()
        hbox_buttons.addStretch()
        hbox_buttons.addWidget(button_login)
        hbox_buttons.addSpacing(20)
        hbox_buttons.addWidget(button_settings)
        hbox_buttons.addStretch()


        # --- Main vertical layout inside login box ---
        vbox = QVBoxLayout()
        vbox.addLayout(top_layout)
        vbox.addSpacing(20)
        vbox.addLayout(hbox_password)
        vbox.addSpacing(20)
        vbox.addLayout(hbox_buttons)
        login_box.setLayout(vbox)

        # --- Center login box ---
        hbox = QHBoxLayout()
        hbox.addStretch()
        hbox.addWidget(login_box)
        hbox.addStretch()

        v_main = QVBoxLayout()
        v_main.addStretch()
        v_main.addLayout(hbox)
        v_main.addStretch()

        self.setLayout(v_main)

    def open_settings(self):
        # Hide login box
        self.login_box.hide()

        # Create settings page and set parent to main window
        self.settings_page = SettingsPage()
        self.settings_page.setParent(self)
        self.settings_page.show()

    # -------------------- Login Check --------------------
    def check_login(self):
        username = self.input_user.text()
        password = self.input_pass.text()
        category = self.combo_user_type.currentText()

        users_in_category = self.credentials.get(category, {})

        if username in users_in_category and users_in_category[username] == password:
            # Open dynamic user page
            from user_pages.user_page import CategoryPage
            self.user_page = CategoryPage(username, category)
            self.user_page.show()
            self.hide()
        else:
            QMessageBox.warning(self, "Error", "Invalid Username or Password")

# -------------------- Run App --------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginApp()
    window.show()
    sys.exit(app.exec_())
