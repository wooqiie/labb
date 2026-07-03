#13.1
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("название:", self.restaurant_name)
        print("тип кухни:", self.cuisine_type)

    def open_restaurant(self):
        print("ресторан открыт!")


newRestaurant = Restaurant("Вкусно", "Русская")

print(newRestaurant.restaurant_name)
print(newRestaurant.cuisine_type)

newRestaurant.describe_restaurant()
newRestaurant.open_restaurant()

#13.2
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("название:", self.restaurant_name)
        print("тип кухни:", self.cuisine_type)
        print()


restaurant1 = Restaurant("Вкуснота", "Русская")
restaurant2 = Restaurant("Time Pizza", "Итальянская")
restaurant3 = Restaurant("Sushiii", "Японская")

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()

#13.3
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating

    def describe_restaurant(self):
        print("название:", self.restaurant_name)
        print("тип кухни:", self.cuisine_type)
        print("рейтинг:", self.rating)

    def update_rating(self, new_rating):
        self.rating = new_rating


restaurant = Restaurant("Вкусно", "Русская", 5)

restaurant.describe_restaurant()

restaurant.update_rating(9)

print("новый рейтинг:", restaurant.rating)