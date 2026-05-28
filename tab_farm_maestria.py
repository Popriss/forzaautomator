import time
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                               QLabel, QSpinBox, QTextEdit, QGroupBox, QLineEdit)
from PySide6.QtCore import Qt

from base_macro import BaseMacroThread
from config_manager import load_farm_settings, save_farm_settings

class FarmMaestriaThread(BaseMacroThread):
    def __init__(self, delay1, delay2, delay3, delay4):
        super().__init__()
        self.delay1 = delay1
        self.delay2 = delay2
        self.delay3 = delay3
        self.delay4 = delay4

    def run(self):
        self.running = True
        self.log_signal.emit("O script vai começar em 5 segundos. Mude para o Forza 6 AGORA!")
        
        for i in range(5, 0, -1):
            if not self.running: return
            self.log_signal.emit(f"Iniciando em {i}...")
            time.sleep(1)
            
        self.log_signal.emit("\n--- INICIANDO MACRO: FARM DE MAESTRIA ---\n")
        ciclo = 1
        
        while self.running:
            self.log_signal.emit(f"=== Iniciando Ciclo {ciclo} ===")
            
            # 1. Aperta 'X'
            self.tap_key('x')
            
            # 2. Espera delay1
            self.log_signal.emit(f"Aguardando {self.delay1} segundos...")
            if self.sleep_interruptible(self.delay1): return
            
            # 3. Aperta 'Enter'
            self.tap_key('enter')
            
            # 4. Espera delay2
            self.log_signal.emit(f"Aguardando {self.delay2} segundos...")
            if self.sleep_interruptible(self.delay2): return
            
            # 5. Aperta 'Enter' de novo
            self.tap_key('enter')
            
            # 6. Espera delay3
            self.log_signal.emit(f"Aguardando {self.delay3} segundos para reiniciar...")
            if self.sleep_interruptible(self.delay3): return
            
            # 7. Segura 'W'
            if self.delay4 > 0:
                self.log_signal.emit(f"Segurando 'W' por {self.delay4} segundos...")
                if self.hold_key('w', self.delay4): return
            
            self.log_signal.emit(f"=== Fim do Ciclo {ciclo} ===\n")
            ciclo += 1


class FarmMaestriaTab(QWidget):
    def __init__(self):
        super().__init__()
        self.macro_thread = None
        self.settings = load_farm_settings()
        
        main_layout = QVBoxLayout(self)

        # --- Tutorial ---
        tutorial_group = QGroupBox("Tutorial")
        tutorial_group.setStyleSheet("font-weight: bold; margin-top: 10px;")
        tutorial_layout = QVBoxLayout()

        step1 = QLabel("1. Vá em 'Centro Criativo', depois em 'EventLab', e por fim 'Jogar Evento'")
        step1.setStyleSheet("font-weight: normal;")
        step1.setWordWrap(True)
        
        step2_layout = QHBoxLayout()
        step2_lbl = QLabel("2. Busque pelo mapa de código:")
        step2_lbl.setStyleSheet("font-weight: normal;")
        step2_code = QLineEdit("890169683")
        step2_code.setReadOnly(True)
        step2_code.setStyleSheet("font-weight: normal; background-color: #333; color: white; padding: 2px;")
        step2_code.setMaximumWidth(100)
        step2_layout.addWidget(step2_lbl)
        step2_layout.addWidget(step2_code)
        step2_layout.addStretch()

        step3 = QLabel("3. Necessita deixar o R2/RT do controle pressionado (Recomendo um elástico)")
        step3.setStyleSheet("font-weight: normal;")
        step3.setWordWrap(True)

        step4 = QLabel("4. Inicie o Script, para ele reiniciar a Corrida sempre que ela finalizar!")
        step4.setStyleSheet("font-weight: normal;")
        step4.setWordWrap(True)

        tutorial_layout.addWidget(step1)
        tutorial_layout.addLayout(step2_layout)
        tutorial_layout.addWidget(step3)
        tutorial_layout.addWidget(step4)
        tutorial_group.setLayout(tutorial_layout)
        main_layout.addWidget(tutorial_group)

        # --- Área de Configurações ---
        config_group = QGroupBox("Configurações de Tempo (em segundos)")
        config_group.setStyleSheet("font-weight: bold; margin-top: 10px;")
        config_layout = QVBoxLayout()
        
        # Delay 1
        d1_layout = QHBoxLayout()
        lbl1 = QLabel("Espera após apertar 'X':")
        lbl1.setStyleSheet("font-weight: normal;")
        d1_layout.addWidget(lbl1)
        self.d1_spin = QSpinBox()
        self.d1_spin.setValue(self.settings.get("delay1", 3))
        self.d1_spin.setRange(1, 100)
        self.d1_spin.setStyleSheet("font-weight: normal;")
        self.d1_spin.valueChanged.connect(self.save_settings)
        d1_layout.addWidget(self.d1_spin)
        config_layout.addLayout(d1_layout)

        # Delay 2
        d2_layout = QHBoxLayout()
        lbl2 = QLabel("Espera após o 1º 'Enter':")
        lbl2.setStyleSheet("font-weight: normal;")
        d2_layout.addWidget(lbl2)
        self.d2_spin = QSpinBox()
        self.d2_spin.setValue(self.settings.get("delay2", 9))
        self.d2_spin.setRange(1, 100)
        self.d2_spin.setStyleSheet("font-weight: normal;")
        self.d2_spin.valueChanged.connect(self.save_settings)
        d2_layout.addWidget(self.d2_spin)
        config_layout.addLayout(d2_layout)

        # Delay 3
        d3_layout = QHBoxLayout()
        lbl3 = QLabel("Espera final antes do Loop:")
        lbl3.setStyleSheet("font-weight: normal;")
        d3_layout.addWidget(lbl3)
        self.d3_spin = QSpinBox()
        self.d3_spin.setValue(self.settings.get("delay3", 40))
        self.d3_spin.setRange(1, 300)
        self.d3_spin.setStyleSheet("font-weight: normal;")
        self.d3_spin.valueChanged.connect(self.save_settings)
        d3_layout.addWidget(self.d3_spin)
        config_layout.addLayout(d3_layout)

        # Delay 4
        d4_layout = QHBoxLayout()
        lbl4 = QLabel("Tempo segurando 'W':")
        lbl4.setStyleSheet("font-weight: normal;")
        d4_layout.addWidget(lbl4)
        self.d4_spin = QSpinBox()
        self.d4_spin.setValue(self.settings.get("delay4", 0))
        self.d4_spin.setRange(0, 300)
        self.d4_spin.setStyleSheet("font-weight: normal;")
        self.d4_spin.valueChanged.connect(self.save_settings)
        d4_layout.addWidget(self.d4_spin)
        config_layout.addLayout(d4_layout)
        
        config_group.setLayout(config_layout)
        main_layout.addWidget(config_group)

        # --- Botões ---
        btn_layout = QHBoxLayout()
        self.btn_start = QPushButton("INICIAR MACRO")
        self.btn_start.setStyleSheet("background-color: #2e7d32; color: white; font-weight: bold; padding: 15px; border-radius: 5px;")
        self.btn_start.setCursor(Qt.PointingHandCursor)
        self.btn_start.clicked.connect(self.start_macro)
        
        self.btn_stop = QPushButton("PARAR MACRO")
        self.btn_stop.setStyleSheet("background-color: #c62828; color: white; font-weight: bold; padding: 15px; border-radius: 5px;")
        self.btn_stop.setCursor(Qt.PointingHandCursor)
        self.btn_stop.setEnabled(False)
        self.btn_stop.clicked.connect(self.stop_macro)
        
        btn_layout.addWidget(self.btn_start)
        btn_layout.addWidget(self.btn_stop)
        main_layout.addLayout(btn_layout)

        # --- Área de Logs ---
        main_layout.addWidget(QLabel("Console / Logs:"))
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setStyleSheet("background-color: #1e1e1e; color: #4af626; font-family: Consolas, monospace;")
        main_layout.addWidget(self.log_area)

    def save_settings(self):
        self.settings["delay1"] = self.d1_spin.value()
        self.settings["delay2"] = self.d2_spin.value()
        self.settings["delay3"] = self.d3_spin.value()
        self.settings["delay4"] = self.d4_spin.value()
        save_farm_settings(self.settings)

    def log_msg(self, msg):
        self.log_area.append(msg)
        scrollbar = self.log_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def start_macro(self):
        self.log_area.clear()
        self.btn_start.setEnabled(False)
        self.btn_stop.setEnabled(True)
        self.btn_start.setStyleSheet("background-color: #555555; color: white; font-weight: bold; padding: 15px; border-radius: 5px;")
        
        self.macro_thread = FarmMaestriaThread(self.d1_spin.value(), self.d2_spin.value(), self.d3_spin.value(), self.d4_spin.value())
        self.macro_thread.log_signal.connect(self.log_msg)
        self.macro_thread.finished.connect(self.macro_finished)
        self.macro_thread.start()

    def stop_macro(self):
        if self.macro_thread and self.macro_thread.isRunning():
            self.log_msg("\n[!] Parando macro... Aguarde a finalização do ciclo atual.")
            self.macro_thread.stop()
            self.btn_stop.setEnabled(False)

    def macro_finished(self):
        self.log_msg("\n--- MACRO PARADA ---")
        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)
        self.btn_start.setStyleSheet("background-color: #2e7d32; color: white; font-weight: bold; padding: 15px; border-radius: 5px;")
