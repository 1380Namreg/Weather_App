import PIL.Image
import customtkinter as ctk
from ..json_folder.read_json import read
from .window import main_window
import os
import PIL
# Pillow - модуль для роботы с изображениями, импортируеться как PIL
class WeatherImage(ctk.CTkLabel):
    def __init__(self, width, height, master, name_json, count):
        self.WIDTH = width
        self.HEIGHT = height
        self.NAME_JSON = name_json
        self.COUNT = count
        ctk.CTkLabel.__init__(
            self, 
            master,
            text = "",
            image = self.load_image()
        )
    def load_image(self):
        data_weather = read(self.NAME_JSON)
        if 'weather' in self.NAME_JSON:
            image_name = data_weather["weather"][0]['icon']
        else:
            image_name = data_weather['list'][self.COUNT]["weather"][0]['icon']
        image_path = os.path.abspath(__file__+f'/../../../media/images/{image_name}.png')
        # PIL.Image.open - открывает картинку по пути
        # ctk.CTkImage - класс customtkinter который работает с изображениями
        image = ctk.CTkImage(
            light_image = PIL.Image.open(image_path),
            size = (self.WIDTH, self.HEIGHT)
        )
        return image
    
image = WeatherImage(width=170, height=160, name_json="weather_data.json", count=0, master=main_window)
image.place(x = 380, y = 170)