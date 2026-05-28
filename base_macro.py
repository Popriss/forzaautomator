import time
import pydirectinput
from PySide6.QtCore import QThread, Signal

class BaseMacroThread(QThread):
    log_signal = Signal(str)

    def __init__(self):
        super().__init__()
        self.running = False

    def tap_key(self, key, delay=0.1):
        """Pressiona e solta uma tecla com um pequeno atraso."""
        if not self.running: return
        self.log_signal.emit(f"[{time.strftime('%H:%M:%S')}] Pressionando '{key}'")
        pydirectinput.keyDown(key)
        time.sleep(delay)
        pydirectinput.keyUp(key)

    def sleep_interruptible(self, seconds):
        """Dorme em pequenos intervalos para que o botão de Parar funcione rapidamente.
        Retorna True se foi interrompido (running passou a False), False caso contrário."""
        intervals = int(seconds * 10)
        for _ in range(intervals):
            if not self.running:
                return True
            time.sleep(0.1)
        return False

    def hold_key(self, key, seconds):
        """Segura uma tecla por X segundos."""
        if not self.running: return True
        self.log_signal.emit(f"[{time.strftime('%H:%M:%S')}] Segurando '{key}' por {seconds} segundos")
        pydirectinput.keyDown(key)
        interrupted = self.sleep_interruptible(seconds)
        pydirectinput.keyUp(key)
        return interrupted

    def stop(self):
        self.running = False
