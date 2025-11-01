from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, 
    QPushButton, QMessageBox
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt

class RegisterPage(QWidget):
    def __init__(self, switch_to_login, user_manager):
        super().__init__()
        self.switch_to_login = switch_to_login
        self.user_manager = user_manager
        self.init_ui()
        
    def init_ui(self):
        self.resize(480, 360)
        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Judul
        title = QLabel("Create New Account 💜")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))

        # Input username
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Username")

        # Input password
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.Password)

        # Konfirmasi password
        self.confirm_input = QLineEdit()
        self.confirm_input.setPlaceholderText("Confirm Password")
        self.confirm_input.setEchoMode(QLineEdit.Password)

        # Tombol buat akun
        create_btn = QPushButton("Create Account")
        create_btn.setFont(QFont("Segoe UI", 11, QFont.Bold))
        create_btn.clicked.connect(self.handle_register)

        # Tombol kembali
        back_btn = QPushButton("Back to Login")
        back_btn.setFont(QFont("Segoe UI", 10))
        back_btn.clicked.connect(self.switch_to_login)

        # Tambahkan ke layout
        layout.addWidget(title)
        layout.addWidget(self.user_input)
        layout.addWidget(self.pass_input)
        layout.addWidget(self.confirm_input)
        layout.addWidget(create_btn)
        layout.addWidget(back_btn)

    def handle_register(self):
        user = self.user_input.text()
        p1 = self.pass_input.text()
        p2 = self.confirm_input.text()
        
        if p1 != p2: 
            QMessageBox.warning(self, "Error", "Password tidak sama.")
            return

        success, message = self.user_manager.register_user(user, p1)
        
        if success:
            QMessageBox.information(self, "Success", f"{message} 💙")
            self.switch_to_login()
        else:
            QMessageBox.warning(self, "Error", message)
