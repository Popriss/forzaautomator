import time
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                               QLabel, QSpinBox, QTextEdit, QGroupBox, QLineEdit, QFrame)
from PySide6.QtCore import Qt

from base_macro import BaseMacroThread
from config_manager import load_farm_settings, save_farm_settings

# ==============================================================================
# ESTILOS LOCAIS
# ==============================================================================
BTN_START = """
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #FF0080, stop:1 #FF3399);
        color: white;
        font-weight: 700;
        font-size: 14px;
        padding: 14px;
        border-radius: 8px;
        border: none;
    }
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #CC0066, stop:1 #E6007A);
    }
    QPushButton:disabled {
        background: #1C1C1C;
        color: #555555;
        border: 1px solid #2A2A2A;
    }
"""
BTN_STOP = """
    QPushButton {
        background: transparent;
        color: #FF1744;
        font-weight: 700;
        font-size: 14px;
        padding: 14px;
        border-radius: 8px;
        border: 2px solid #FF1744;
    }
    QPushButton:hover {
        background: rgba(255, 23, 68, 0.1);
    }
    QPushButton:disabled {
        background: transparent;
        color: #333333;
        border: 1px solid #2A2A2A;
    }
"""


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
            self.log_signal.emit(f"Aguardando {self.delay3} segundos...")
            if self.sleep_interruptible(self.delay3): return
            
            # 7. Segura 'W'
            if self.delay4 > 0:
                self.log_signal.emit(f"Segurando 'W' por {self.delay4} segundos...")
                if self.hold_key('w', self.delay4): return
            
            self.log_signal.emit(f"=== Fim do Ciclo {ciclo}... Reiniciando! ===\n")
            ciclo += 1


class FarmMaestriaTab(QWidget):
    def __init__(self):
        super().__init__()
        self.macro_thread = None
        self.settings = load_farm_settings()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 12, 20, 20)
        main_layout.setSpacing(12)

        # --- Tutorial ---
        tutorial_group = QGroupBox("📖  Como Usar")
        tutorial_layout = QVBoxLayout()
        tutorial_layout.setSpacing(8)

        steps_data = [
            ("1.", "Vá em 'Centro Criativo' → 'EventLab' → 'Jogar Evento'"),
            ("2.", None),  # Special: has code field
            ("3.", "Garanta que está com o 'Subaru - IMPREZA 22B-STI VERION' Full Maestria"),
            ("4.", "Vá em 'Dificuldade e Configurações'"),
            ("5.", "Selecione 'Direção Automática', 'Câmbio Automático', 'Frenagem Assistida' e 'Controle de Tração e Estabilidade' Ligados."),
            ("6.", "Inicie a corrida e faça a primeira volta, somente segurando o 'W' até o fim. (Verifique se vai pegar o, no mínimo, 8.5x de Multiplicador)"),
            ("7.", "Inicie o Script abaixo e ele reiniciará e fará a corrida automaticamente!"),
            ("8.", "Opcional: Vá configurando os tempos de acordo com o seu PC!"),
        ]

        for num, text in steps_data:
            if text is None:
                # Step 2 with inline code
                step2_layout = QHBoxLayout()
                step2_lbl = QLabel(f"{num}  Busque pelo mapa de código:")
                step2_lbl.setStyleSheet("font-weight: normal; font-size: 13px;")
                
                step2_code = QLineEdit("591 139 593")
                step2_code.setReadOnly(True)
                step2_code.setStyleSheet("""
                    font-weight: 700;
                    background-color: #0D0D0D;
                    color: #00E5FF;
                    padding: 4px 10px;
                    border-radius: 4px;
                    border: 1px solid #2A2A2A;
                    font-family: "Cascadia Code", Consolas, monospace;
                """)
                step2_code.setMaximumWidth(110)
                step2_layout.addWidget(step2_lbl)
                step2_layout.addWidget(step2_code)
                step2_layout.addStretch()
                tutorial_layout.addLayout(step2_layout)
            else:
                lbl = QLabel(f"{num}  {text}")
                lbl.setStyleSheet("font-weight: normal; font-size: 13px; color: #CCCCCC;")
                lbl.setWordWrap(True)
                tutorial_layout.addWidget(lbl)

        tutorial_group.setLayout(tutorial_layout)
        main_layout.addWidget(tutorial_group)

        # --- Área de Configurações ---
        config_group = QGroupBox("⏱  Tempos (segundos)")
        config_layout = QVBoxLayout()
        config_layout.setSpacing(10)
        
        delay_items = [
            ("Espera após apertar 'X':", "delay1", 3, 1, 120),
            ("Espera após o 1º 'Enter':", "delay2", 9, 1, 120),
            ("Espera final antes do Loop:", "delay3", 4, 1, 120),
            ("Tempo segurando 'W':", "delay4", 36, 1, 120),
        ]
        
        self.spins = {}
        for label_text, key, default, min_val, max_val in delay_items:
            row = QHBoxLayout()
            lbl = QLabel(label_text)
            lbl.setStyleSheet("font-weight: normal; font-size: 13px; color: #CCCCCC;")
            row.addWidget(lbl)
            row.addStretch()
            
            spin = QSpinBox()
            spin.setValue(self.settings.get(key, default))
            spin.setRange(min_val, max_val)
            spin.setSuffix(" s")
            spin.valueChanged.connect(self.save_settings)
            self.spins[key] = spin
            row.addWidget(spin)
            config_layout.addLayout(row)

        # Referências diretas para manter compatibilidade
        self.d1_spin = self.spins["delay1"]
        self.d2_spin = self.spins["delay2"]
        self.d3_spin = self.spins["delay3"]
        self.d4_spin = self.spins["delay4"]
        
        config_group.setLayout(config_layout)
        main_layout.addWidget(config_group)

        # --- Botões ---
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        
        self.btn_start = QPushButton("▶ INICIAR MACRO")
        self.btn_start.setStyleSheet(BTN_START)
        self.btn_start.setCursor(Qt.PointingHandCursor)
        self.btn_start.clicked.connect(self.start_macro)
        
        self.btn_stop = QPushButton("⏹ PARAR")
        self.btn_stop.setStyleSheet(BTN_STOP)
        self.btn_stop.setCursor(Qt.PointingHandCursor)
        self.btn_stop.setEnabled(False)
        self.btn_stop.clicked.connect(self.stop_macro)
        
        btn_layout.addWidget(self.btn_start, 3)
        btn_layout.addWidget(self.btn_stop, 2)
        main_layout.addLayout(btn_layout)

        # --- Área de Logs ---
        lbl_log = QLabel("📟 Telemetria")
        lbl_log.setStyleSheet("font-weight: 600; font-size: 12px; color: #555555; margin-top: 4px;")
        main_layout.addWidget(lbl_log)
        
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setPlaceholderText("Os logs do macro aparecerão aqui...")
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
