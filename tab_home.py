import os
import sys
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                               QLabel, QFrame, QSizePolicy)
from PySide6.QtCore import Qt, QUrl, QRectF
from PySide6.QtGui import QDesktopServices, QFont, QPixmap, QPainter, QPainterPath
from PySide6.QtWidgets import QApplication


def get_resource_path(filename):
    """Retorna o caminho correto do recurso, seja em dev ou no executável."""
    if getattr(sys, 'frozen', False):
        base = sys._MEIPASS if hasattr(sys, '_MEIPASS') else os.path.dirname(sys.executable)
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, filename)


class RoundedBanner(QWidget):
    """Widget que exibe uma imagem com cantos arredondados, responsivo à largura."""
    def __init__(self, image_path, radius=14, parent=None):
        super().__init__(parent)
        self.radius = radius
        self.original_pixmap = QPixmap(image_path)
        self.setMinimumHeight(100)
        self.setMaximumHeight(160)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

    def paintEvent(self, event):
        if self.original_pixmap.isNull():
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w = self.width()
        h = self.height()

        # Escala a imagem para cobrir o widget inteiro (crop centralizado)
        scaled = self.original_pixmap.scaled(w, h, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        x_offset = (scaled.width() - w) // 2
        y_offset = (scaled.height() - h) // 2
        cropped = scaled.copy(x_offset, y_offset, w, h)

        # Clip com cantos arredondados
        path = QPainterPath()
        path.addRoundedRect(QRectF(0, 0, w, h), self.radius, self.radius)
        painter.setClipPath(path)
        painter.drawPixmap(0, 0, cropped)
        painter.end()


# ==============================================================================
# ESTILOS LOCAIS DE BOTÃO
# ==============================================================================
BTN_PINK = """
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #FF0080, stop:1 #FF3399);
        color: white;
        font-weight: 700;
        font-size: 13px;
        padding: 12px 24px;
        border-radius: 8px;
        border: none;
    }
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #CC0066, stop:1 #E6007A);
    }
    QPushButton:pressed {
        background: #990052;
    }
"""

BTN_CYAN_OUTLINE = """
    QPushButton {
        background: transparent;
        color: #00E5FF;
        font-weight: 700;
        font-size: 13px;
        padding: 12px 24px;
        border-radius: 8px;
        border: 2px solid #00E5FF;
    }
    QPushButton:hover {
        background: rgba(0, 229, 255, 0.1);
        color: #00E5FF;
    }
    QPushButton:pressed {
        background: rgba(0, 229, 255, 0.2);
    }
"""


class HomeTab(QWidget):
    def __init__(self):
        super().__init__()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 16, 24, 24)
        main_layout.setSpacing(0)
        
        # --- Banner ---
        banner_path = get_resource_path("forza_banner.png")
        self.banner = RoundedBanner(banner_path, radius=14)
        main_layout.addWidget(self.banner)
        
        main_layout.addSpacing(16)
        
        # --- Título ---
        lbl_title = QLabel("FORZA AUTOMATOR")
        lbl_title.setFont(QFont("Segoe UI", 24, QFont.Black))
        lbl_title.setStyleSheet("color: #FF0080; letter-spacing: 2px;")
        lbl_title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(lbl_title)
        
        lbl_subtitle = QLabel("Automatize suas corridas e domine as pistas.")
        lbl_subtitle.setStyleSheet("font-size: 13px; color: #777777; margin-bottom: 8px;")
        lbl_subtitle.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(lbl_subtitle)
        
        # --- Separador ---
        separator = QFrame()
        separator.setFixedHeight(1)
        separator.setStyleSheet("background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 transparent, stop:0.3 #FF0080, stop:0.7 #00E5FF, stop:1 transparent);")
        main_layout.addSpacing(8)
        main_layout.addWidget(separator)
        main_layout.addSpacing(20)
        
        # --- Card: Ajude o Criador (PIX) ---
        pix_frame = QFrame()
        pix_frame.setStyleSheet("""
            QFrame {
                background-color: #161616;
                border-radius: 12px;
                border: 1px solid #2A2A2A;
            }
        """)
        pix_layout = QVBoxLayout(pix_frame)
        pix_layout.setContentsMargins(20, 18, 20, 18)
        pix_layout.setSpacing(10)
        
        lbl_pix_title = QLabel("☕  Gostou? Ajude o criador!")
        lbl_pix_title.setStyleSheet("font-weight: 700; font-size: 15px; color: #E8E8E8; border: none;")
        lbl_pix_title.setAlignment(Qt.AlignCenter)
        pix_layout.addWidget(lbl_pix_title)
        
        self.pix_key = "edb228b0-3159-4882-a88c-0a59a93fbe08"
        lbl_pix_key = QLabel(f"Chave PIX:  {self.pix_key}")
        lbl_pix_key.setStyleSheet("""
            font-family: "Cascadia Code", Consolas, monospace;
            font-size: 12px;
            border: none;
            color: #00E5FF;
            background-color: #0D0D0D;
            padding: 8px 12px;
            border-radius: 6px;
        """)
        lbl_pix_key.setAlignment(Qt.AlignCenter)
        lbl_pix_key.setTextInteractionFlags(Qt.TextSelectableByMouse)
        pix_layout.addWidget(lbl_pix_key)
        
        btn_copy_pix = QPushButton("📋  Copiar Chave PIX")
        btn_copy_pix.setCursor(Qt.PointingHandCursor)
        btn_copy_pix.setStyleSheet(BTN_PINK)
        btn_copy_pix.clicked.connect(self.copy_pix)
        
        pix_btn_layout = QHBoxLayout()
        pix_btn_layout.setAlignment(Qt.AlignCenter)
        pix_btn_layout.addWidget(btn_copy_pix)
        pix_layout.addLayout(pix_btn_layout)
        
        self.lbl_pix_status = QLabel("")
        self.lbl_pix_status.setStyleSheet("color: #00E676; border: none; font-size: 12px;")
        self.lbl_pix_status.setAlignment(Qt.AlignCenter)
        pix_layout.addWidget(self.lbl_pix_status)
        
        main_layout.addWidget(pix_frame)
        
        main_layout.addSpacing(16)
        
        # --- Feedback ---
        btn_feedback = QPushButton("💬  Envie seu comentário / Sugestões")
        btn_feedback.setCursor(Qt.PointingHandCursor)
        btn_feedback.setStyleSheet(BTN_CYAN_OUTLINE)
        btn_feedback.clicked.connect(self.open_feedback)
        
        feed_layout = QHBoxLayout()
        feed_layout.setAlignment(Qt.AlignCenter)
        feed_layout.addWidget(btn_feedback)
        main_layout.addLayout(feed_layout)
        
        main_layout.addStretch()
        
        # --- Rodapé ---
        lbl_footer = QLabel("v1.0  ·  Feito com ❤️ por Popriss")
        lbl_footer.setStyleSheet("font-size: 11px; color: #444444;")
        lbl_footer.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(lbl_footer)

    def copy_pix(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(self.pix_key)
        self.lbl_pix_status.setText("✅  Chave PIX copiada!")

    def open_feedback(self):
        link = "https://docs.google.com/forms/d/e/1FAIpQLSc7mxMiQ9DbHtakl-Lwk8U_tzEpBf__ZYtzG5vawwocIxOuzA/viewform?usp=publish-editor"
        QDesktopServices.openUrl(QUrl(link))
