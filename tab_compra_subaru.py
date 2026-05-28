import time
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                               QLabel, QSpinBox, QTextEdit, QGroupBox, QComboBox,
                               QDialog, QScrollArea, QDoubleSpinBox, QFrame)
from PySide6.QtCore import Qt

from base_macro import BaseMacroThread
import config_manager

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
BTN_CONFIG = """
    QPushButton {
        background: #1C1C1C;
        color: #888888;
        font-size: 18px;
        padding: 12px;
        border-radius: 8px;
        border: 1px solid #2A2A2A;
    }
    QPushButton:hover {
        background: #252525;
        color: #E8E8E8;
        border: 1px solid #FF0080;
    }
    QPushButton:disabled {
        color: #333333;
        border: 1px solid #1C1C1C;
    }
"""


class CompraSubaruThread(BaseMacroThread):
    def __init__(self, num_loops, steps):
        super().__init__()
        self.num_loops = num_loops
        self.steps = steps

    def press_seq(self, key, delay, times=1):
        for _ in range(times):
            if not self.running: return True
            self.tap_key(key)
            if self.sleep_interruptible(delay): return True
        return False

    def run(self):
        self.running = True
        self.log_signal.emit("O script vai começar em 5 segundos. Mude para o Forza 6 AGORA!")
        
        for i in range(5, 0, -1):
            if not self.running: return
            self.log_signal.emit(f"Iniciando em {i}...")
            time.sleep(1)
            
        self.log_signal.emit(f"\n--- INICIANDO COMPRA E MAESTRIA SUBARU ({self.num_loops} Ciclos) ---\n")
        
        for ciclo in range(1, self.num_loops + 1):
            if not self.running: break
            
            self.log_signal.emit(f"=== Iniciando Ciclo {ciclo} de {self.num_loops} ===")
            
            # Percorre a lista de passos dinamicamente
            for step in self.steps:
                if not self.running: break
                
                # Executa o passo
                if self.press_seq(step['key'], step['delay'], step.get('times', 1)):
                    return
            
            self.log_signal.emit(f"=== Fim do Ciclo {ciclo} ===\n")


class SubaruConfigDialog(QDialog):
    def __init__(self, steps, parent=None):
        super().__init__(parent)
        self.setWindowTitle("⚙️  Configurar Tempos do Subaru")
        self.resize(520, 620)
        self.steps = steps
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(14)
        
        lbl_info = QLabel("Ajuste os tempos de espera de cada passo (em segundos):")
        lbl_info.setStyleSheet("font-weight: 600; font-size: 14px; color: #CCCCCC;")
        main_layout.addWidget(lbl_info)
        
        # Area rolável
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(scroll_content)
        self.scroll_layout.setSpacing(6)
        
        self.spinboxes = {}
        
        for idx, step in enumerate(self.steps):
            row = QHBoxLayout()
            lbl = QLabel(f"{idx+1}. {step['desc']}")
            lbl.setStyleSheet("font-size: 13px; color: #CCCCCC;")
            
            spin = QDoubleSpinBox()
            spin.setRange(0.1, 300.0)
            spin.setSingleStep(0.1)
            spin.setValue(step['delay'])
            spin.setSuffix(" s")
            
            self.spinboxes[idx] = spin
            
            row.addWidget(lbl)
            row.addStretch()
            row.addWidget(spin)
            self.scroll_layout.addLayout(row)
            
        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll)
        
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        
        btn_save = QPushButton("💾  Salvar Configurações")
        btn_save.setCursor(Qt.PointingHandCursor)
        btn_save.setStyleSheet(BTN_START)
        btn_save.clicked.connect(self.save_and_close)
        
        btn_cancel = QPushButton("Cancelar")
        btn_cancel.setCursor(Qt.PointingHandCursor)
        btn_cancel.setStyleSheet(BTN_STOP)
        btn_cancel.clicked.connect(self.reject)
        
        btn_layout.addWidget(btn_save, 3)
        btn_layout.addWidget(btn_cancel, 2)
        main_layout.addLayout(btn_layout)
        
    def save_and_close(self):
        for idx, step in enumerate(self.steps):
            step['delay'] = round(self.spinboxes[idx].value(), 2)
        config_manager.save_subaru_steps(self.steps)
        self.accept()


class CompraSubaruTab(QWidget):
    def __init__(self):
        super().__init__()
        self.macro_thread = None
        self.steps = config_manager.load_subaru_steps()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 12, 20, 20)
        main_layout.setSpacing(12)

        # --- Tutorial ---
        tutorial_group = QGroupBox("📖  Como Usar")
        tutorial_layout = QVBoxLayout()
        tutorial_layout.setSpacing(8)

        steps_text = [
            "1.  Inicie o Script quando estiver em uma Casa/Garagem.",
            "2.  Na aba de 'Comprar e Vender', garanta que a caixa selecionada é a de 'Concessionária'.",
            "3.  Inicie o Script abaixo para compra e maestria automática dos Subarus.",
        ]
        for text in steps_text:
            lbl = QLabel(text)
            lbl.setStyleSheet("font-weight: normal; font-size: 13px; color: #CCCCCC;")
            lbl.setWordWrap(True)
            tutorial_layout.addWidget(lbl)

        tutorial_group.setLayout(tutorial_layout)
        main_layout.addWidget(tutorial_group)

        # --- Área de Configurações ---
        config_group = QGroupBox("🔧  Configurações do Loop")
        config_layout = QVBoxLayout()
        config_layout.setSpacing(10)
        
        # Modo de Cálculo
        mode_layout = QHBoxLayout()
        lbl_mode = QLabel("Modo de execução:")
        lbl_mode.setStyleSheet("font-weight: normal; font-size: 13px; color: #CCCCCC;")
        mode_layout.addWidget(lbl_mode)
        mode_layout.addStretch()
        
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Ciclos (Bruta)", "Pontos de Maestria (÷30)"])
        self.mode_combo.currentIndexChanged.connect(self.on_mode_changed)
        mode_layout.addWidget(self.mode_combo)
        
        config_layout.addLayout(mode_layout)
        
        # Num Loops
        loop_layout = QHBoxLayout()
        self.lbl_loop = QLabel("Quantidade de Ciclos:")
        self.lbl_loop.setStyleSheet("font-weight: normal; font-size: 13px; color: #CCCCCC;")
        loop_layout.addWidget(self.lbl_loop)
        loop_layout.addStretch()
        
        self.loops_spin = QSpinBox()
        self.loops_spin.setValue(10)
        self.loops_spin.setRange(1, 99999)
        loop_layout.addWidget(self.loops_spin)
        
        config_layout.addLayout(loop_layout)
        config_group.setLayout(config_layout)
        main_layout.addWidget(config_group)

        # --- Botões ---
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        
        self.btn_start = QPushButton("▶  INICIAR MACRO")
        self.btn_start.setStyleSheet(BTN_START)
        self.btn_start.setCursor(Qt.PointingHandCursor)
        self.btn_start.clicked.connect(self.start_macro)
        
        self.btn_stop = QPushButton("⏹  PARAR")
        self.btn_stop.setStyleSheet(BTN_STOP)
        self.btn_stop.setCursor(Qt.PointingHandCursor)
        self.btn_stop.setEnabled(False)
        self.btn_stop.clicked.connect(self.stop_macro)
        
        self.btn_config = QPushButton("⚙")
        self.btn_config.setStyleSheet(BTN_CONFIG)
        self.btn_config.setCursor(Qt.PointingHandCursor)
        self.btn_config.setToolTip("Configurar tempos do macro")
        self.btn_config.clicked.connect(self.open_config)
        
        btn_layout.addWidget(self.btn_start, 4)
        btn_layout.addWidget(self.btn_stop, 3)
        btn_layout.addWidget(self.btn_config, 1)
        main_layout.addLayout(btn_layout)

        # --- Área de Logs ---
        lbl_log = QLabel("📟  Telemetria")
        lbl_log.setStyleSheet("font-weight: 600; font-size: 12px; color: #555555; margin-top: 4px;")
        main_layout.addWidget(lbl_log)
        
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setPlaceholderText("Os logs do macro aparecerão aqui...")
        main_layout.addWidget(self.log_area)

    def on_mode_changed(self, index):
        if index == 0:
            self.lbl_loop.setText("Quantidade de Ciclos:")
            self.loops_spin.setValue(10)
        else:
            self.lbl_loop.setText("Pontos de Maestria totais:")
            self.loops_spin.setValue(300)

    def open_config(self):
        # Recarrega steps antes de abrir a tela
        self.steps = config_manager.load_subaru_steps()
        dialog = SubaruConfigDialog(self.steps, self)
        if dialog.exec():
            self.log_msg("[*] Configurações de tempo atualizadas e salvas com sucesso.")

    def log_msg(self, msg):
        self.log_area.append(msg)
        scrollbar = self.log_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def start_macro(self):
        self.log_area.clear()
        
        input_val = self.loops_spin.value()
        if self.mode_combo.currentIndex() == 1:
            loops = input_val // 30
            if loops <= 0:
                self.log_msg("[ERRO] Você precisa de pelo menos 30 pontos para executar 1 ciclo completo.")
                return
            self.log_msg(f"[*] Calculado {loops} ciclos com base em {input_val} pontos de maestria.\n")
        else:
            loops = input_val
            
        self.btn_start.setEnabled(False)
        self.btn_stop.setEnabled(True)
        self.btn_config.setEnabled(False)
        
        # Garante que vai usar as configs mais recentes
        self.steps = config_manager.load_subaru_steps()
        
        self.macro_thread = CompraSubaruThread(loops, self.steps)
        self.macro_thread.log_signal.connect(self.log_msg)
        self.macro_thread.finished.connect(self.macro_finished)
        self.macro_thread.start()

    def stop_macro(self):
        if self.macro_thread and self.macro_thread.isRunning():
            self.log_msg("\n[!] Parando macro... Aguarde a finalização da ação atual.")
            self.macro_thread.stop()
            self.btn_stop.setEnabled(False)

    def macro_finished(self):
        self.log_msg("\n--- MACRO FINALIZADA ---")
        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)
        self.btn_config.setEnabled(True)
