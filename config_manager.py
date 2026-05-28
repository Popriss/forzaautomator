import json
import os

CONFIG_FILE = "macro_settings.json"

# Sequência padrão de passos do Subaru
DEFAULT_SUBARU_STEPS = [
    {"id": 0, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 1, "desc": "Aperta 'Backspace'", "key": "backspace", "delay": 1.0, "times": 1},
    {"id": 2, "desc": "Aperta 'Seta para Cima'", "key": "up", "delay": 0.7, "times": 2},
    {"id": 3, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 4, "desc": "Aperta 'Seta para a Direita'", "key": "right", "delay": 0.7, "times": 3},
    {"id": 5, "desc": "Aperta 'Enter'", "key": "enter", "delay": 4.0, "times": 1},
    {"id": 6, "desc": "Aperta 'Enter'", "key": "enter", "delay": 2.0, "times": 1},
    {"id": 7, "desc": "Aperta 'Enter'", "key": "enter", "delay": 2.0, "times": 1},
    {"id": 8, "desc": "Aperta 'Enter'", "key": "enter", "delay": 4.0, "times": 1},
    {"id": 9, "desc": "Aperta 'Enter' (MUITO LONGO)", "key": "enter", "delay": 15.0, "times": 1},
    {"id": 10, "desc": "Aperta 'Esc' (LONGO)", "key": "esc", "delay": 10.0, "times": 1},
    {"id": 11, "desc": "Aperta 'Seta para a Direita'", "key": "right", "delay": 0.7, "times": 1},
    {"id": 12, "desc": "Aperta 'Seta para Baixo'", "key": "down", "delay": 0.7, "times": 1},
    {"id": 13, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 14, "desc": "Aperta 'Seta para Baixo'", "key": "down", "delay": 0.7, "times": 7},
    {"id": 15, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 16, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 17, "desc": "Aperta 'Seta para a Direita'", "key": "right", "delay": 0.7, "times": 1},
    {"id": 18, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 19, "desc": "Aperta 'Seta para Cima'", "key": "up", "delay": 0.7, "times": 1},
    {"id": 20, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 21, "desc": "Aperta 'Seta para Cima'", "key": "up", "delay": 0.7, "times": 1},
    {"id": 22, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 23, "desc": "Aperta 'Seta para Cima'", "key": "up", "delay": 0.7, "times": 1},
    {"id": 24, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 25, "desc": "Aperta 'Seta para a Esquerda'", "key": "left", "delay": 0.7, "times": 1},
    {"id": 26, "desc": "Aperta 'Enter'", "key": "enter", "delay": 1.0, "times": 1},
    {"id": 27, "desc": "Aperta 'Esc'", "key": "esc", "delay": 3.0, "times": 1},
    {"id": 28, "desc": "Aperta 'Esc'", "key": "esc", "delay": 3.0, "times": 1},
    {"id": 29, "desc": "Aperta 'Seta para a Esquerda'", "key": "left", "delay": 0.7, "times": 1},
    {"id": 30, "desc": "Aperta 'Seta para Cima'", "key": "up", "delay": 0.7, "times": 1}
]

def load_subaru_steps():
    if not os.path.exists(CONFIG_FILE):
        return DEFAULT_SUBARU_STEPS.copy()
        
    try:
        with open(CONFIG_FILE, 'r') as f:
            data = json.load(f)
            return data.get("subaru_steps", DEFAULT_SUBARU_STEPS.copy())
    except Exception:
        return DEFAULT_SUBARU_STEPS.copy()

def save_subaru_steps(steps):
    data = {}
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                data = json.load(f)
        except Exception:
            pass
            
    data["subaru_steps"] = steps
    with open(CONFIG_FILE, 'w') as f:
        json.dump(data, f, indent=4)

DEFAULT_FARM_SETTINGS = {
    "delay1": 3,
    "delay2": 9,
    "delay3": 40,
    "delay4": 0
}

def load_farm_settings():
    if not os.path.exists(CONFIG_FILE):
        return DEFAULT_FARM_SETTINGS.copy()
        
    try:
        with open(CONFIG_FILE, 'r') as f:
            data = json.load(f)
            return data.get("farm_settings", DEFAULT_FARM_SETTINGS.copy())
    except Exception:
        return DEFAULT_FARM_SETTINGS.copy()

def save_farm_settings(settings):
    data = {}
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                data = json.load(f)
        except Exception:
            pass
            
    data["farm_settings"] = settings
    with open(CONFIG_FILE, 'w') as f:
        json.dump(data, f, indent=4)

