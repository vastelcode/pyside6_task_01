# модуль с виджетами

# PySide6
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QRadioButton, QSlider, QPushButton
from PySide6.QtCore import Qt

# внутренние импорты
from utils import load_font
from config.static_data import path_montserrat_m
from config.constants import FIXED_SIZE, IGNORED_SIZE, ORIENTATION_H


# кнопка
class Button(QPushButton):

    def __init__(self,text: str,handler = None,object_name: None | str = None):

        super().__init__(text)

        if object_name:

            self.setObjectName(object_name)
        
        if handler:

            self.clicked.connect(handler)
        

# текстовый элемент
class Text(QLabel):

    def __init__(self, text: str, object_name: str | None = None):

        super().__init__(text)

        font = load_font(path_montserrat_m)

        self.setFont(font)

        if object_name:
            self.setObjectName(object_name)

# компонент шапки

class Header(QWidget):

    def __init__(self):

        # реализация наследования
        super().__init__()

        # ограничиваем элемент
        self.setFixedSize(330,50)

        # определяем шаблон
        layout = QHBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        layout.setSpacing(50)
        self.setLayout(layout)

        # загружаем изображение
        # image = load_image(path_image_header)

        # загружаем шрифт
        font = load_font(path_montserrat_m)

        # определяем текстовый элемент
        text = QLabel('Settings')
        text.setFont(font)

        # задаём имена
        text.setObjectName('text_header')
        # image.setObjectName('img_header')
        self.setObjectName('header')

        # вставляем элементы в шаблон
        # layout.addWidget(image)
        layout.addWidget(text)

class SelectGender(QWidget):

    def __init__(self):

        # реализуем наследование
        super().__init__()

        self.setSizePolicy(IGNORED_SIZE, FIXED_SIZE)

        # вводим значение гендера
        self.gender = 'Male'

        # определяем шаблон
        layout = QVBoxLayout()
        self.setLayout(layout)

        # определяем текстовый элемент
        text = Text('SHOW ME')

        # определяем блок с выбором
        self.option = QWidget()

        # определяем шаблон для него
        option_layout = QHBoxLayout(self.option)

        # создаём заговолок и радио-кнопки
        text_option = Text('Gender')
        self.radio_male = QRadioButton('Male',self.option)
        self.radio_male.setChecked(True)
        self.radio_female = QRadioButton('Female',self.option)

        self.radio_male.setCheckable(True)
        self.radio_male.clicked.connect(self.set_male)
        self.radio_female.clicked.connect(self.set_female)

        # добавляем элементы в шаблон
        option_layout.addWidget(text_option)
        option_layout.addWidget(self.radio_male)
        option_layout.addWidget(self.radio_female)

        # выводим их на экран
        layout.addWidget(text)
        layout.addWidget(self.option)
    
    # сеттер
    def set_male(self):

        self.gender = 'Male'
    
    def set_female(self):

        self.gender = 'Female'
    
    # геттер
    def get_gender(self):

        return self.gender

class SelectAge(QWidget):

    def __init__(self):

        # реализуем наследование
        super().__init__()

        # фиксируем высоту
        self.setSizePolicy(IGNORED_SIZE, FIXED_SIZE)

        # создаём layout для элемента
        main_layout = QVBoxLayout(self)

        # определяем текст
        text = Text('Age')

        # создаём слайдер
        self.slider = QSlider(ORIENTATION_H,self)

        # задаём ограничения
        self.slider.setMinimum(18)
        self.slider.setMaximum(60)

        # вешаем обработчик
        self.slider.valueChanged.connect(self.change_value)

        # определяем текст зо значением
        self.text_value = Text('18')

        # задаём имена
        self.slider.setObjectName('slider')

        # добавляем элементы в шаблон
        main_layout.addWidget(text)
        main_layout.addWidget(self.slider)
        main_layout.addWidget(self.text_value)
    
    def change_value(self,value):

        self.text_value.setText(f'{value}')
    
    def get_age(self):

        return self.slider.value()

