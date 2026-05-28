import sys
import os
import tempfile
from PySide6.QtWidgets import QApplication, QMainWindow, QTabWidget, QMessageBox, QProgressDialog
from PySide6.QtGui import QIcon, QPalette, QColor
from PySide6.QtCore import Qt

from tab_home import HomeTab
from tab_farm_maestria import FarmMaestriaTab
from tab_compra_subaru import CompraSubaruTab
from updater import UpdateCheckerThread, DownloadUpdateThread

CURRENT_VERSION = "1.2"

# ==============================================================================
# PALETA DE CORES - FORZA HORIZON THEME
# ==============================================================================
COLORS = {
    "bg_dark":      "#0D0D0D",
    "bg_card":      "#161616",
    "bg_input":     "#1C1C1C",
    "bg_hover":     "#252525",
    "border":       "#2A2A2A",
    "border_light": "#3A3A3A",
    "text":         "#E8E8E8",
    "text_dim":     "#888888",
    "text_muted":   "#555555",
    "accent_pink":  "#FF0080",
    "accent_pink_h":"#CC0066",
    "accent_cyan":  "#00E5FF",
    "accent_cyan_h":"#00B8CC",
    "success":      "#00E676",
    "danger":       "#FF1744",
}

# ==============================================================================
# STYLESHEET GLOBAL
# ==============================================================================
GLOBAL_STYLE = f"""
    * {{
        font-family: "Segoe UI", "Roboto", "Arial", sans-serif;
    }}
    QMainWindow {{
        background-color: {COLORS["bg_dark"]};
    }}
    QWidget {{
        background-color: {COLORS["bg_dark"]};
        color: {COLORS["text"]};
    }}

    /* ===== TABS ===== */
    QTabWidget::pane {{
        border: none;
        background: {COLORS["bg_dark"]};
        margin-top: -1px;
    }}
    QTabBar {{
        background: {COLORS["bg_card"]};
    }}
    QTabBar::tab {{
        background: {COLORS["bg_card"]};
        color: {COLORS["text_dim"]};
        padding: 14px 24px;
        font-weight: 600;
        font-size: 13px;
        border: none;
        border-bottom: 3px solid transparent;
        margin: 0px;
    }}
    QTabBar::tab:selected {{
        background-color: {COLORS["bg_dark"]};
        color: {COLORS["accent_pink"]};
        border-bottom: 3px solid {COLORS["accent_pink"]};
    }}
    QTabBar::tab:hover:!selected {{
        background-color: {COLORS["bg_hover"]};
        color: {COLORS["text"]};
    }}

    /* ===== GROUP BOXES ===== */
    QGroupBox {{
        border: 1px solid {COLORS["border"]};
        border-radius: 10px;
        margin-top: 24px;
        padding: 20px 14px 14px 14px;
        font-weight: 700;
        font-size: 13px;
        color: {COLORS["accent_pink"]};
        background-color: {COLORS["bg_card"]};
    }}
    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        padding: 4px 12px;
        left: 16px;
        background-color: {COLORS["bg_card"]};
        border-radius: 4px;
    }}
    QGroupBox QLabel {{
        background-color: transparent;
    }}

    /* ===== INPUTS ===== */
    /* QSpinBox e QDoubleSpinBox são estilizados via QPalette para manter as setas nativas */
    QLineEdit {{
        background-color: {COLORS["bg_input"]};
        color: {COLORS["accent_cyan"]};
        border: 1px solid {COLORS["border_light"]};
        border-radius: 6px;
        padding: 6px 10px;
        font-size: 13px;
    }}
    QComboBox {{
        background-color: {COLORS["bg_input"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border_light"]};
        border-radius: 6px;
        padding: 6px 10px;
        font-size: 13px;
    }}
    QComboBox::drop-down {{
        border: none;
        padding-right: 8px;
    }}
    QComboBox QAbstractItemView {{
        background-color: {COLORS["bg_card"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border_light"]};
        selection-background-color: {COLORS["accent_pink"]};
    }}

    /* ===== LOG AREA ===== */
    QTextEdit {{
        background-color: #080808;
        color: {COLORS["accent_cyan"]};
        border: 1px solid {COLORS["border"]};
        border-radius: 8px;
        font-family: "Cascadia Code", "Consolas", "Courier New", monospace;
        font-size: 12px;
        padding: 10px;
    }}

    /* ===== SCROLL AREA ===== */
    QScrollArea {{
        border: none;
        background-color: {COLORS["bg_card"]};
    }}
    QScrollBar:vertical {{
        background: {COLORS["bg_card"]};
        width: 8px;
        border-radius: 4px;
    }}
    QScrollBar::handle:vertical {{
        background: {COLORS["border_light"]};
        border-radius: 4px;
        min-height: 30px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: {COLORS["accent_pink"]};
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}

    /* ===== LABELS ===== */
    QLabel {{
        color: {COLORS["text"]};
        font-size: 13px;
    }}

    /* ===== TOOLTIPS ===== */
    QToolTip {{
        background-color: {COLORS["bg_card"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["accent_pink"]};
        border-radius: 4px;
        padding: 6px;
        font-size: 12px;
    }}

    /* ===== PROGRESS DIALOG ===== */
    QProgressBar {{
        background-color: {COLORS["bg_input"]};
        border: 1px solid {COLORS["border"]};
        border-radius: 6px;
        text-align: center;
        color: {COLORS["text"]};
        font-weight: bold;
    }}
    QProgressBar::chunk {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 {COLORS["accent_pink"]}, stop:1 {COLORS["accent_cyan"]});
        border-radius: 5px;
    }}
"""

# ==============================================================================
# JANELA PRINCIPAL COM ABAS (TABS)
# ==============================================================================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Forza Automator")
        self.resize(560, 680)
        self.setMinimumSize(480, 550)
        
        # Cria o componente de abas
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)
        
        # --- Adicionando as Abas ---
        self.tab_home = HomeTab()
        self.tabs.addTab(self.tab_home, "  🏠  Início  ")
        
        self.tab_farm_maestria = FarmMaestriaTab()
        self.tabs.addTab(self.tab_farm_maestria, "  🏁  Farm Maestria  ")
        
        self.tab_compra_subaru = CompraSubaruTab()
        self.tabs.addTab(self.tab_compra_subaru, "  🚗  Compra Subaru  ")
        
        # A aba inicial padrão será a primeira (Início)
        self.tabs.setCurrentIndex(0)

        # Inicia a verificação de atualizações
        self.check_for_updates()

    def check_for_updates(self):
        self.update_checker = UpdateCheckerThread(CURRENT_VERSION)
        self.update_checker.update_available.connect(self.show_update_prompt)
        self.update_checker.start()

    def show_update_prompt(self, version, download_url, release_notes):
        reply = QMessageBox.question(
            self,
            "Atualização Disponível",
            f"Uma nova versão ({version}) está disponível!\n\nNotas da atualização:\n{release_notes}\n\nDeseja atualizar agora?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes
        )
        if reply == QMessageBox.Yes:
            self.start_download(download_url)

    def start_download(self, url):
        self.progress_dialog = QProgressDialog("Baixando atualização...", "Cancelar", 0, 100, self)
        self.progress_dialog.setWindowTitle("Atualizando")
        self.progress_dialog.setWindowModality(Qt.WindowModal)
        self.progress_dialog.setAutoClose(True)
        self.progress_dialog.setAutoReset(True)
        
        # Cria um arquivo temporário para salvar o instalador
        temp_dir = tempfile.gettempdir()
        self.installer_path = os.path.join(temp_dir, "ForzaAutomator_Update.exe")
        
        self.downloader = DownloadUpdateThread(url, self.installer_path)
        self.downloader.progress_updated.connect(self.update_progress)
        self.downloader.download_finished.connect(self.install_update)
        self.downloader.error_occurred.connect(self.download_error)
        
        self.downloader.start()
        self.progress_dialog.show()

    def update_progress(self, bytes_read, total_bytes):
        if total_bytes > 0:
            percentage = int((bytes_read / total_bytes) * 100)
            self.progress_dialog.setValue(percentage)
        
        if self.progress_dialog.wasCanceled():
            self.downloader.terminate()

    def install_update(self, path):
        QMessageBox.information(self, "Download Concluído", "A atualização será instalada agora. O programa vai fechar.")
        os.startfile(path)
        sys.exit()

    def download_error(self, err_msg):
        self.progress_dialog.cancel()
        QMessageBox.critical(self, "Erro", f"Falha ao baixar a atualização:\n{err_msg}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    # Paleta escura para que o Fusion desenhe setas e controles nativos em cores claras
    dark_palette = QPalette()
    dark_palette.setColor(QPalette.Window, QColor(COLORS["bg_dark"]))
    dark_palette.setColor(QPalette.WindowText, QColor(COLORS["text"]))
    dark_palette.setColor(QPalette.Base, QColor(COLORS["bg_input"]))
    dark_palette.setColor(QPalette.AlternateBase, QColor(COLORS["bg_card"]))
    dark_palette.setColor(QPalette.Text, QColor(COLORS["text"]))
    dark_palette.setColor(QPalette.Button, QColor(COLORS["bg_hover"]))
    dark_palette.setColor(QPalette.ButtonText, QColor(COLORS["text"]))
    dark_palette.setColor(QPalette.Highlight, QColor(COLORS["accent_pink"]))
    dark_palette.setColor(QPalette.HighlightedText, QColor("#ffffff"))
    app.setPalette(dark_palette)
    
    app.setStyleSheet(GLOBAL_STYLE)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
