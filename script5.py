class Car:
  def __init__(self, brand, model, color="белый", year=0):
    self.brand = brand
    self.model = model
    self.color = color
    self.year = int(year)

  def get_info(self):
    print (f"\nМарка - {self.brand}, Модель - {self.model}, Цвет - {self.color}, Год издания - {self.year}")

  def set_brand(self, new_brand):
    self.brand = new_brand

  def set_model(self, new_model):
    self.model = new_model

  def set_color(self, new_color):
    self.color = new_color

  def set_year(self, new_year):
    self.year = new_year

car1 = Car("Porsche", "Cayman", "Черный", 2016)
car2 = Car("Лада", "Веста", year=2020)
car3 = Car("Volkswagen", "Passat", "Зеленый")
car4 = Car("Volvo", "C70", "Синий", 2005)
cars = [car1, car2, car3, car4]

for car in cars:
  car.get_info()

print () # добавил пустую строчку для лучшей читабельности

car1.set_model("911")
car2.set_color("Серебряный")
car3.set_year(2003)
car4.set_brand("Вольво")

for car in cars:
  car.get_info()
