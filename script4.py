class Book:
  def __init__(self, name, author, year):
    self.name = name
    self.author = author
    self.year = int(year)

  def get_info(self):
    print (f"\nНазвание книги - {self.name}, Автор - {self.author}, Год издания - {self.year}")

  def set_name(self, new_name):
    self.name = new_name

  def set_author(self, new_author):
    self.author = new_author

  def set_year(self, new_year):
    self.year = new_year

book1 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967)
book2 = Book("1984", "Джордж Оруэлл", 1949)
book3 = Book("Гарри Поттер и философский камень", "Джоан Роулинг", 1997)
books = [book1, book2, book3]

for book in books:
  book.get_info()

book1.set_year(1966)
book3.set_author("Роулинг")
book2.set_name("Восемьдесят четвертый")

print () # добавил пустую строчку для лучшей читабельности

for book in books:
  book.get_info()
