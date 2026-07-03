#14.1
class Restaurant:
    def __init__(self, name):
        self.name = name


class IceCreamStand(Restaurant):
    def __init__(self, name):
        super().__init__(name)
        self.flavors = ["вишня", "карамель", "ваниль"]

    def show_flavors(self):
        print("сорта мороженого:")
        for flavor in self.flavors:
            print(flavor)


ice = IceCreamStand("Холодный Арт")
ice.show_flavors()

#14.2
class Restaurant:
    def __init__(self, name):
        self.name = name


class IceCreamStand(Restaurant):
    def __init__(self, name, location, time):
        super().__init__(name)

        self.location = location
        self.time = time

        self.flavors = ["вишня", "карамель"]

    def show_flavors(self):
        print(self.flavors)

    def add_flavor(self, flavor):
        self.flavors.append(flavor)

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)

    def check_flavor(self, flavor):
        if flavor in self.flavors:
            print("есть")
        else:
            print("нет")

    def stick(self):
        print("мороженое на палочке")

    def soft(self):
        print("мягкое мороженое")

    def cone(self):
        print("мороженое в рожке")


ice = IceCreamStand("Холодный Арт", "улица Московская 43", "10:00-21:00")

print(ice.location)
print(ice.time)

ice.show_flavors()

ice.add_flavor("ваниль")
ice.show_flavors()

ice.remove_flavor("карамель")
ice.show_flavors()

ice.check_flavor("вишня")
ice.check_flavor("банан")

ice.stick()
ice.soft()
ice.cone()

#14.3
from tkinter import *


class Restaurant:
    def __init__(self, name):
        self.name = name


class IceCreamStand(Restaurant):
    def __init__(self, name, location, time):
        super().__init__(name)

        self.location = location
        self.time = time

        self.flavors = ["вишня", "карамель", "ваниль"]

    def show(self):
        listbox.delete(0, END)
        for flavor in self.flavors:
            listbox.insert(END, flavor)

    def add_flavor(self):
        flavor = entry.get()

        if flavor != "":
            self.flavors.append(flavor)
            self.show()

        entry.delete(0, END)

    def remove_flavor(self):
        flavor = entry.get()

        if flavor in self.flavors:
            self.flavors.remove(flavor)

        self.show()
        entry.delete(0, END)

    def check_flavor(self):
        flavor = entry.get()

        if flavor in self.flavors:
            result["text"] = "такой вкус есть!"
        else:
            result["text"] = "такого вкуса нет."

        entry.delete(0, END)


ice = IceCreamStand(
    "Холодный Арт",
    "ул Московская 43",
    "10:00 - 21:00"
)

window = Tk()
window.title("Кафе-мороженое")
window.geometry("400x400")

Label(window, text="Кафе-мороженое", font=("Arial", 16)).pack(pady=5)

Label(window, text="название: " + ice.name).pack()
Label(window, text="адрес: " + ice.location).pack()
Label(window, text="время работы: " + ice.time).pack()

Label(window, text="").pack()

entry = Entry(window, width=25)
entry.pack()

Button(window, text="добавить вкус", command=ice.add_flavor).pack(pady=2)

Button(window, text="удалить вкус", command=ice.remove_flavor).pack(pady=2)

Button(window, text="проверить вкус", command=ice.check_flavor).pack(pady=2)

listbox = Listbox(window, width=30, height=8)
listbox.pack(pady=10)

result = Label(window, text="")
result.pack()

ice.show()

window.mainloop()