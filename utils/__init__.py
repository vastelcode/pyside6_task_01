# модуль с функциями-помощниками

# PySide6
from PySide6.QtGui import QFontDatabase, QFont, QPixmap
from PySide6.QtWidgets import QLabel

def load_font(path: str, point_size: int = 12):

    # добавляем шрифт в базу
    font_id = QFontDatabase.addApplicationFont(path)

    # в случае неудачи
    if font_id == -1:

        print(f'Не удалось загрузить шрифт по адресу {path}')
        return
    
    # получаем список семейств
    familes = QFontDatabase.applicationFontFamilies(font_id)

    if familes:
        # получаем первое семейство
        family = familes[0]

        # создаём шрифт
        font = QFont(family, point_size)

        return font

def load_image(path: str):

    # загружаем изображение
    pixmap = QPixmap(path)

    # если не удалось загрузить
    if pixmap.isNull():

        print(f'Не удалось загрузить изображение {path}')
        return
    
    # создаём оболочку для изображения
    label = QLabel()
    label.setPixmap(pixmap)

    # возвращаем
    return label

