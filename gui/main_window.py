from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout

from config.static_data import path_styles
from config.constants import FIXED_SIZE, IGNORED_SIZE

# компонент окна
class MainWindow(QMainWindow):

    def __init__(self, title: str):

        """
        Docstring для __init__
        
        :param title: заголовок окна
        :type title: str
        """

        super().__init__()

        # устанавливаем минимальные размеры
        self.setMinimumSize(350,700)

        # устанавливаем заголовок окна
        self.setWindowTitle(title)

        # определяем центральный виджет
        self.widget = QWidget()
        self.setCentralWidget(self.widget)

        # задаём глобальный layout, куда будем добавлять элементы
        self.global_layout = QVBoxLayout(self.widget)
        self.global_layout.setContentsMargins(10,10,10,10)

        # определяем фиксирующий контейнер 
        self.fixed_widget = QWidget()
        self.fixed_widget.setMinimumWidth(330)
        
        # определяем layout для фиксирующего контейнера
        self.layout_fixed_widget = QVBoxLayout(self.fixed_widget)

        # добавляем в глобальный layout
        self.global_layout.addWidget(self.fixed_widget)

        # задаём имена
        self.fixed_widget.setObjectName('fixed_widget')
        self.widget.setObjectName('main_widget')

        # подключаем стили
        self.init_styles()

        self.fixed_widget.setSizePolicy(IGNORED_SIZE, FIXED_SIZE)
    
    # инициализация стилей
    def init_styles(self):

        with open(path_styles) as file:

            self.setStyleSheet(file.read())
    
    # функция для добавления виджета в окно

    def add_widget(self, widget: QWidget):

        self.layout_fixed_widget.addWidget(widget)
        