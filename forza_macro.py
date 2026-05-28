import sys
import os
import tempfile
from PySide6.QtWidgets import QApplication, QMainWindow, QTabWidget, QMessageBox, QProgressDialog
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt

from tab_home import HomeTab
from tab_farm_maestria import FarmMaestriaTab
from tab_compra_subaru import CompraSubaruTab
from updater import UpdateCheckerThread, DownloadUpdateThread

CURRENT_VERSION = "1.0"

# ==============================================================================
# JANELA PRINCIPAL COM ABAS (TABS)
# ==============================================================================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Forza Automator - Multi Macros")
        self.resize(500, 600)
        
        # Cria o componente de abas
        self.tabs = QTabWidget()
        
        # Estilo para as abas
        self.tabs.setStyleSheet("""
            QTabBar::tab {
                padding: 12px 20px;
                font-weight: bold;
                font-size: 14px;
            }
            QTabBar::tab:selected {
                background-color: #3b3b3b;
                color: #4af626;
                border-bottom: 2px solid #4af626;
            }
        """)
        
        self.setCentralWidget(self.tabs)
        
        # --- Adicionando as Abas ---
        self.tab_home = HomeTab()
        self.tabs.addTab(self.tab_home, "Início")
        
        self.tab_farm_maestria = FarmMaestriaTab()
        self.tabs.addTab(self.tab_farm_maestria, "Farm de Maestria")
        
        self.tab_compra_subaru = CompraSubaruTab()
        self.tabs.addTab(self.tab_compra_subaru, "Compra Subaru")
        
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
    # Estilo escuro padrão
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
