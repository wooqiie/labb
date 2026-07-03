#15.1
from tkinter import *
import requests


def weather():
    city = entry.get()

    if city == "":
        result["text"] = "введите название города"
        return

    url = f"https://wttr.in/{city}?format=3"

    try:
        text = requests.get(url).text
        result["text"] = text
    except:
        result["text"] = "ошибка подключения"


window = Tk()
window.title("погода")
window.geometry("500x350")
window.configure(bg="#f6d6df")      # розовый фон
window.resizable(False, False)

title = Label(
    window,
    text="прогноз погоды",
    font=("Georgia", 20, "bold"),
    fg="#6d1f33",
    bg="#f6d6df"
)
title.pack(pady=15)

frame = Frame(
    window,
    bg="#f8ece7",
    bd=3,
    relief="ridge"
)
frame.pack(padx=20, pady=10, fill="both", expand=True)

Label(
    frame,
    text="введите название города",
    font=("Arial", 12),
    fg="#5a3a2e",
    bg="#f8ece7"
).pack(pady=(20, 8))

entry = Entry(
    frame,
    width=30,
    font=("Arial", 12),
    justify="center",
    bg="#fff8f5",
    fg="#5a3a2e",
    bd=2
)
entry.pack()

Button(
    frame,
    text="узнать погоду",
    font=("Arial", 11, "bold"),
    bg="#7b2138",
    fg="white",
    activebackground="#9c4560",
    activeforeground="white",
    width=18,
    command=weather
).pack(pady=20)

result = Label(
    frame,
    text="",
    font=("Arial", 12),
    fg="#5a3a2e",
    bg="#f8ece7",
    wraplength=360,
    justify="center"
)
result.pack(pady=10)

window.mainloop()

#15.2
from tkinter import *
import requests


def dog_fact():
    url = "https://dogapi.dog/api/v2/facts"

    try:
        data = requests.get(url).json()
        fact = data["data"][0]["attributes"]["body"]

        translate_url = "https://translate.googleapis.com/translate_a/single"
        params = {
            "client": "gtx",
            "sl": "en",
            "tl": "ru",
            "dt": "t",
            "q": fact
        }

        translate = requests.get(translate_url, params=params).json()

        result["text"] = translate[0][0][0]

    except:
        result["text"] = "не удалось получить факт"


window = Tk()
window.title("факты о собаках")
window.geometry("550x400")
window.configure(bg="#f6d6df")
window.resizable(False, False)

title = Label(
    window,
    text="случайный факт о собаках",
    font=("Georgia", 20, "bold"),
    fg="#6d1f33",
    bg="#f6d6df"
)
title.pack(pady=15)

frame = Frame(
    window,
    bg="#f8ece7",
    bd=3,
    relief="ridge"
)
frame.pack(padx=20, pady=10, fill="both", expand=True)

Label(
    frame,
    text="нажмите кнопку, чтобы получить новый факт",
    font=("Arial", 12),
    fg="#5a3a2e",
    bg="#f8ece7"
).pack(pady=(25, 20))

Button(
    frame,
    text="получить факт",
    font=("Arial", 11, "bold"),
    bg="#7b2138",
    fg="white",
    activebackground="#9c4560",
    activeforeground="white",
    width=18,
    command=dog_fact
).pack()

result = Label(
    frame,
    text="",
    font=("Arial", 12),
    fg="#5a3a2e",
    bg="#f8ece7",
    wraplength=430,
    justify="center"
)
result.pack(pady=30)

window.mainloop()