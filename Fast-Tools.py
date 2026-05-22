import sys
import subprocess
from PyQt6.QtWidgets import (QApplication, QMainWindow, QTabWidget, QVBoxLayout, 
                             QPushButton, QWidget, QGridLayout)

# Твій конфіг тут. Якщо хочеш додати кнопки, просто редагуй цей словник
config_data = {
    "Maintenance": [
        {"name": "Clean IconCache", "cmd": "del /f /s /q %localappdata%\\IconCache.db & taskkill /f /im explorer.exe & start explorer.exe"},
        {"name": "SFC Scannow", "cmd": "sfc /scannow"},
        {"name": "Restart Explorer", "cmd": "taskkill /f /im explorer.exe & start explorer.exe"},
        {"name": "Defrag (Dfrgui)", "cmd": "dfrgui"}
    ],
    "Tools": [
        {"name": "Control Panel", "cmd": "control"},
        {"name": "Disk Cleanup", "cmd": "cleanmgr"},
        {"name": "Temp Folder", "cmd": "start %temp%"}
    ],
    "Downloads": [
        {"name": "Download All Tools", "cmd": "start https://drive.google.com/drive/folders/1csWwgDsniQW276RBumLs6YGPU_JrAA_k", "style": "background-color: #2e7d32;"}
    ]
}

class FastTool(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fast-Tool | All-in-One")
        self.resize(550, 600)
        self.setStyleSheet("QMainWindow { background-color: #121212; }")
        
        self.tabs = QTabWidget()
        self.build_ui(config_data)
        self.setCentralWidget(self.tabs)

    def build_ui(self, config):
        for category, tools in config.items():
            tab = QWidget()
            layout = QVBoxLayout()
            grid = QGridLayout()
            for i, tool in enumerate(tools):
                btn = QPushButton(tool["name"])
                btn.setStyleSheet(f"{tool.get('style', 'background-color: #262626; color: white;')} border-radius: 6px; padding: 12px; font-weight: bold;")
                btn.clicked.connect(lambda _, c=tool["cmd"]: subprocess.Popen(c, shell=True))
                grid.addWidget(btn, i // 2, i % 2)
            layout.addLayout(grid)
            layout.addStretch()
            tab.setLayout(layout)
            self.tabs.addTab(tab, category)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FastTool()
    window.show()
    sys.exit(app.exec())