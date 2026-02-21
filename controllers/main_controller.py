# внутренние модули
from gui import MainWindow, SelectAge, SelectGender, Button


class MainController:

    def __init__(self, title: str):
        
        self.window = MainWindow(title)
        self.select_age = SelectAge()
        self.select_gender = SelectGender()
        self.button = Button('Send', self.on_send)

        self.window.add_widget(self.select_gender)
        self.window.add_widget(self.select_age)
        self.window.add_widget(self.button)
    
    def on_send(self):
        
        gender = self.select_gender.get_gender()
        age = self.select_age.get_age()

        print(gender, age)
    
    def show(self):

        self.window.show()
