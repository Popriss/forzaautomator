from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                               QLabel, QFrame)
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices, QFont, QClipboard
from PySide6.QtWidgets import QApplication

class HomeTab(QWidget):
    def __init__(self):
        super().__init__()
        
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)
        main_layout.setSpacing(20)
        
        # --- Título ---
        lbl_title = QLabel("Bem-vindo ao Forza Automator")
        title_font = QFont("Arial", 22, QFont.Bold)
        lbl_title.setFont(title_font)
        lbl_title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(lbl_title)
        
        lbl_subtitle = QLabel("A ferramenta definitiva para automatizar suas ações no jogo.")
        lbl_subtitle.setStyleSheet("font-size: 14px; color: #aaaaaa;")
        lbl_subtitle.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(lbl_subtitle)
        
        main_layout.addSpacing(30)
        
        # --- Ajude o Criador (PIX) ---
        pix_frame = QFrame()
        pix_frame.setStyleSheet("""
            QFrame {
                background-color: #2b2b2b;
                border-radius: 10px;
                border: 1px solid #4af626;
            }
        """)
        pix_layout = QVBoxLayout(pix_frame)
        
        lbl_pix_title = QLabel("Gostou do programa? Ajude o criador!")
        lbl_pix_title.setStyleSheet("font-weight: bold; font-size: 16px; border: none;")
        lbl_pix_title.setAlignment(Qt.AlignCenter)
        pix_layout.addWidget(lbl_pix_title)
        
        self.pix_key = "edb228b0-3159-4882-a88c-0a59a93fbe08"
        lbl_pix_key = QLabel(f"PIX: {self.pix_key}")
        lbl_pix_key.setStyleSheet("font-family: Consolas, monospace; font-size: 14px; border: none; color: #4af626;")
        lbl_pix_key.setAlignment(Qt.AlignCenter)
        pix_layout.addWidget(lbl_pix_key)
        
        btn_copy_pix = QPushButton("Copiar Chave PIX")
        btn_copy_pix.setCursor(Qt.PointingHandCursor)
        btn_copy_pix.setStyleSheet("""
            QPushButton {
                background-color: #4af626;
                color: black;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #3fe01b;
            }
        """)
        btn_copy_pix.clicked.connect(self.copy_pix)
        
        pix_btn_layout = QHBoxLayout()
        pix_btn_layout.setAlignment(Qt.AlignCenter)
        pix_btn_layout.addWidget(btn_copy_pix)
        pix_layout.addLayout(pix_btn_layout)
        
        self.lbl_pix_status = QLabel("")
        self.lbl_pix_status.setStyleSheet("color: #4af626; border: none;")
        self.lbl_pix_status.setAlignment(Qt.AlignCenter)
        pix_layout.addWidget(self.lbl_pix_status)
        
        main_layout.addWidget(pix_frame)
        
        main_layout.addSpacing(20)
        
        # --- Feedback ---
        btn_feedback = QPushButton("Envie seu comentário / Sugestões")
        btn_feedback.setCursor(Qt.PointingHandCursor)
        btn_feedback.setStyleSheet("""
            QPushButton {
                background-color: #1565c0;
                color: white;
                font-weight: bold;
                padding: 15px;
                border-radius: 5px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #0d47a1;
            }
        """)
        btn_feedback.clicked.connect(self.open_feedback)
        
        feed_layout = QHBoxLayout()
        feed_layout.setAlignment(Qt.AlignCenter)
        feed_layout.addWidget(btn_feedback)
        main_layout.addLayout(feed_layout)
        
        main_layout.addStretch()

    def copy_pix(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(self.pix_key)
        self.lbl_pix_status.setText("Chave PIX copiada para a área de transferência!")

    def open_feedback(self):
        link = "https://docs.google.com/forms/d/e/1FAIpQLSc7mxMiQ9DbHtakl-Lwk8U_tzEpBf__ZYtzG5vawwocIxOuzA/viewform?usp=publish-editor"
        QDesktopServices.openUrl(QUrl(link))
