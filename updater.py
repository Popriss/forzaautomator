import os
import json
import urllib.request
import urllib.error
from PySide6.QtCore import QThread, Signal

# Substitua pelas URLs do seu repositório no GitHub!
# Exemplo de URL Raw: https://raw.githubusercontent.com/SEU_NOME/SEU_REPOSITORIO/main/version.json
UPDATE_JSON_URL = "https://raw.githubusercontent.com/SEU_USUARIO/SEU_REPOSITORIO/main/version.json"

class UpdateCheckerThread(QThread):
    update_available = Signal(str, str, str) # version, download_url, release_notes

    def __init__(self, current_version):
        super().__init__()
        self.current_version = current_version

    def run(self):
        try:
            # Fazemos o request com um User-Agent para o GitHub não bloquear
            req = urllib.request.Request(UPDATE_JSON_URL, headers={'User-Agent': 'ForzaAutomator/1.0'})
            with urllib.request.urlopen(req, timeout=5) as response:
                data = json.loads(response.read().decode('utf-8'))
                
                remote_version = data.get("version", "0.0")
                download_url = data.get("download_url", "")
                release_notes = data.get("release_notes", "Atualizações de rotina.")

                # Verifica se a versão remota é maior que a versão atual
                if self.is_newer(remote_version, self.current_version):
                    self.update_available.emit(remote_version, download_url, release_notes)

        except Exception as e:
            # Se falhar (sem internet, link errado), ignoramos silenciosamente para não atrapalhar o usuário
            print(f"Erro ao checar atualizações: {e}")

    def is_newer(self, remote, local):
        try:
            r_parts = [int(x) for x in remote.split('.')]
            l_parts = [int(x) for x in local.split('.')]
            return r_parts > l_parts
        except ValueError:
            return remote != local


class DownloadUpdateThread(QThread):
    progress_updated = Signal(int, int) # bytes_read, total_bytes
    download_finished = Signal(str) # file_path_baixado
    error_occurred = Signal(str)

    def __init__(self, download_url, dest_path):
        super().__init__()
        self.download_url = download_url
        self.dest_path = dest_path

    def run(self):
        try:
            req = urllib.request.Request(self.download_url, headers={'User-Agent': 'ForzaAutomator/1.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                total_size = int(response.info().get('Content-Length', -1))
                bytes_read = 0
                chunk_size = 8192

                with open(self.dest_path, 'wb') as f:
                    while True:
                        chunk = response.read(chunk_size)
                        if not chunk:
                            break
                        f.write(chunk)
                        bytes_read += len(chunk)
                        self.progress_updated.emit(bytes_read, total_size)

            self.download_finished.emit(self.dest_path)
            
        except Exception as e:
            self.error_occurred.emit(str(e))
