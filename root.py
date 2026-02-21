# точка входа в приложение

# стандартная библиотека
from sys import argv

# PySide6
from PySide6.QtWidgets import QApplication

# импорт контролера
from controllers.main_controller import MainController

# создаём приложение
app = QApplication(argv)

controller = MainController('Task App')
controller.show()

# запускаем цикл событий
app.exec()