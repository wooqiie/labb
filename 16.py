#16.1
import tkinter as tk

rates = {
    "usd": 1,
    "eur": 0.92,
    "rub": 90,
    "gbp": 0.79,
    "jpy": 150,
    "cny": 7.2,
    "kzt": 470,
    "try": 32
}

def convert():
    try:
        amount = float(entry_amount.get())

        from_cur = entry_from.get().lower()
        to_cur = entry_to.get().lower()

        if from_cur not in rates or to_cur not in rates:
            result_label.config(text="неизвестная валюта")
            return

        usd = amount / rates[from_cur]
        result = usd * rates[to_cur]

        result_label.config(
            text=f"{amount} {from_cur} → {result:.2f} {to_cur}"
        )

    except:
        result_label.config(text="ошибка ввода")


root = tk.Tk()
root.title("конвертор валют")
root.geometry("380x320")
root.configure(bg="#4b0f1a")

title = tk.Label(
    root,
    text="конвертор валют",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#4b0f1a"
)
title.pack(pady=10)

tk.Label(root, text="введите сумму", fg="white", bg="#4b0f1a").pack()
entry_amount = tk.Entry(root, font=("Arial", 12), justify="center")
entry_amount.pack(pady=8)

tk.Label(root, text="из валюты", fg="white", bg="#4b0f1a").pack()
entry_from = tk.Entry(root, font=("Arial", 12), justify="center")
entry_from.pack(pady=5)

tk.Label(root, text="в валюту", fg="white", bg="#4b0f1a").pack()
entry_to = tk.Entry(root, font=("Arial", 12), justify="center")
entry_to.pack(pady=5)

btn = tk.Button(
    root,
    text="конвертировать",
    command=convert,
    bg="#7a1f2b",
    fg="white",
    font=("Arial", 12, "bold"),
    relief="flat",
    width=20
)
btn.pack(pady=15)

result_label = tk.Label(
    root,
    text="результат",
    fg="white",
    bg="#4b0f1a",
    font=("Arial", 12)
)
result_label.pack(pady=10)

root.mainloop()

#16.2
import tkinter as tk

def show_poem():
    name = entry.get().lower()

    if name == "аня":
        result.config(text="аня любит шоколад,\nсъест его хоть целый склад!")
    elif name == "максим":
        result.config(text="максим сегодня молодец,\nсъел на завтрак огурец!")
    elif name == "дима":
        result.config(text="дима бегает с утра,\nне догонит детвора!")
    elif name == "саша":
        result.config(text="саша любит отдыхать,\nцелый день может проспать!")
    elif name == "катя":
        result.config(text="катя весело поёт,\nвсем улыбки раздаёт!")
    elif name == "артем":
        result.config(text="артем любит помечтать,\nа потом весь день играть!")
    elif name == "полина":
        result.config(text="полина любит рисовать,\nможет целый день мечтать!")
    else:
        result.config(text=f"{name}, ты молодец!\nулыбайся наконец!")

root = tk.Tk()
root.title("стишок по имени")
root.geometry("450x350")
root.configure(bg="#4b0f1a")

title = tk.Label(
    root,
    text="введи имя",
    font=("Arial", 18, "bold"),
    bg="#4b0f1a",
    fg="white"
)
title.pack(pady=20)

entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=10)

button = tk.Button(
    root,
    text="получить стишок",
    command=show_poem,
    bg="#7a1f2b",
    fg="white",
    font=("Arial", 12),
    width=18
)
button.pack(pady=20)

result = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    fg="white",
    bg="#4b0f1a",
    justify="center"
)
result.pack(pady=20)

root.mainloop()