from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, 
    QPushButton, QMessageBox
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt

class LoginPage(QWidget):
    def __init__(self, switch_to_dashboard, switch_to_register, user_manager):
        super().__init__()
        self.switch_to_dashboard = switch_to_dashboard
        self.switch_to_register = switch_to_register
        self.user_manager = user_manager
        self.init_ui()
        
    def init_ui(self):
        # Layout dasar
        self.resize(420, 320)
        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Judul
        title = QLabel("Welcome Back 💙")
        title.setFont(QFont("Segoe UI", 22, QFont.Bold))

        # Input username
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Username")

        # Input password
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.Password)

        # Tombol login
        login_btn = QPushButton("Login")
        login_btn.setFont(QFont("Segoe UI", 11, QFont.Bold))
        login_btn.clicked.connect(self.handle_login)

        # Tombol register
        register_btn = QPushButton("Register")
        register_btn.setFont(QFont("Segoe UI", 10))
        register_btn.clicked.connect(self.switch_to_register)

        # Susun ke layout
        layout.addWidget(title)
        layout.addWidget(self.user_input)
        layout.addWidget(self.pass_input)
        layout.addWidget(login_btn)
        layout.addWidget(register_btn)

    def handle_login(self):
        username = self.user_input.text()
        password = self.pass_input.text()
        if self.user_manager.verify_user(username, password):
            self.switch_to_dashboard(username)
        else:
            QMessageBox.warning(self, "Login Failed", "Username atau password salah.")
