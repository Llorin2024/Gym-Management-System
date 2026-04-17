import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QMessageBox)
import database_operations

class RegisterWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gym - Register New Member")
        self.setFixedSize(300, 400)

        layout = QVBoxLayout()
        
        # Inputs for User Table
        self.u_input = QLineEdit(); self.u_input.setPlaceholderText("New Username")
        self.p_input = QLineEdit(); self.p_input.setPlaceholderText("New Password")
        self.p_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        # Inputs for Member Table
        self.fname_input = QLineEdit(); self.fname_input.setPlaceholderText("First Name")
        self.lname_input = QLineEdit(); self.lname_input.setPlaceholderText("Last Name")
        self.contact_input = QLineEdit(); self.contact_input.setPlaceholderText("Contact Number")
        
        self.reg_btn = QPushButton("Register Member")
        self.reg_btn.clicked.connect(self.handle_registration)

        layout.addWidget(QLabel("Create Member Account"))
        layout.addWidget(self.u_input); layout.addWidget(self.p_input)
        layout.addWidget(self.fname_input); layout.addWidget(self.lname_input)
        layout.addWidget(self.contact_input); layout.addWidget(self.reg_btn)

        container = QWidget(); container.setLayout(layout)
        self.setCentralWidget(container)

    def handle_registration(self):
        success = database_operations.register_new_gym_member(
            self.u_input.text(), self.p_input.text(),
            self.fname_input.text(), self.lname_input.text(), self.contact_input.text()
        )
        if success:
            QMessageBox.information(self, "Success", "Member Registered Successfully!")
            self.close()
        else:
            QMessageBox.critical(self, "Error", "Registration Failed.")

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gym - MariaDB Login")
        self.setFixedSize(300, 250)
        
        self.username_input = QLineEdit(); self.username_input.setPlaceholderText("Username")
        self.password_input = QLineEdit(); self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.handle_login)
        
        self.go_reg_btn = QPushButton("Register New Account")
        self.go_reg_btn.clicked.connect(self.open_registration)
        
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Gym Staff Portal"))
        layout.addWidget(self.username_input); layout.addWidget(self.password_input)
        layout.addWidget(self.login_btn); layout.addWidget(self.go_reg_btn)
        
        container = QWidget(); container.setLayout(layout)
        self.setCentralWidget(container)

    def handle_login(self):
        if database_operations.login_user(self.username_input.text(), self.password_input.text()):
            QMessageBox.information(self, "Success", "Login Successful!")
        else:
            QMessageBox.warning(self, "Error", "Invalid Credentials")

    def open_registration(self):
        self.reg_win = RegisterWindow()
        self.reg_win.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = LoginWindow()
    win.show()
    sys.exit(app.exec())