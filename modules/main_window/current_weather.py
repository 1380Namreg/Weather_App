import customtkinter as ctk
from .forecast_frame import forecast
from ..json_folder.read_json import read 
from .image import WeatherImage
# import module as md
# as в import задает псевдоним, сокращенное имя для модуля

data = read("forecast_data.json")
data_weather = data['list']
count = data["cnt"]

class HourlyData(ctk.CTkFrame):
    def __init__(self, child_master, count):
        ctk.CTkFrame.__init__(
            self = self,
            master = child_master,
            fg_color = "#5DA7B1"
        )
        # padx - pading x
        # master - Параметр который указывает внутри какого елемента создаеться объект
        self.grid(row = 0, column = count, padx = 20)
        temp = data_weather[count]["main"]["temp"]
        # Срезы текста используються для получения определенного отрезка из всего текста
        # Срезы прописываються внутри [] через :, перед ним пишеться начальный индекс, после конечный
        # Пример: "TEXT"[1:3] -> EX
        text_time = data_weather[count]["dt_txt"][11:16]
        if count == 0:
            text_time = "Зараз"
        self.TIME = ctk.CTkLabel(
            master = self,
            text = text_time,
            font = ("Arial", 32, "bold")
        )
        self.IMAGE = WeatherImage(
            master = self,
            width = 80,
            height = 80,
            name_json = "forecast_data.json",
            count = count
        )
        self.TEMP = ctk.CTkLabel(
            master = self,
            text = f'{int(temp)}°',
            font = ("Arial", 32, "bold")
        )
        self.TIME.pack(pady = 5)
        self.IMAGE.pack(pady = 20)
        self.TEMP.pack()

for i in range(count):
    data = HourlyData(child_master = forecast, count = i)