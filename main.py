import sys
from PyQt5.QtWidgets import QApplication
from login_app.login import LoginApp

if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_window = LoginApp()
    login_window.show()
    sys.exit(app.exec_())
