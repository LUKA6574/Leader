from PySide6.QtWidgets import (QMenuBar,QMenu,QLabel,QMainWindow,QVBoxLayout,QWidget,QFileDialog,QMessageBox)
from PySide6.QtGui import QAction
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Leader - 外语阅读器")
        self.resize(800, 600)
        # 暂时放一个标签，证明窗口可以显示内容
        central_label = QLabel("欢迎使用 Leader！")
        self.setCentralWidget(central_label)
class MenuBar(QMenuBar):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.file_menu = QMenu("文件", self)
        self.file_menu.addAction(QAction("打开", self, triggered=self.open_file))
        self.file_menu.addAction(QAction("保存", self, triggered=self.save_file))
        self.file_menu.addAction(QAction())