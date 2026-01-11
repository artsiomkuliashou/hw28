class Student:
  def __init__(self, name, age, marks):
    self.name = name
    self.age = int(age)
    self.marks = marks

  def average(self):
    if len(self.marks) == 0:
      return 0
    else:
      avg = sum(self.marks) / len(self.marks)
      if avg >= 8:
        print (f"Средний бал - {avg:.2f}, Статус - Отличник")
      elif avg >= 4:
        print (f"Средний бал - {avg:.2f}, Статус - Хорошист")
      else:
        print (f"Средний бал - {avg:.2f}, Статус - Троечник")

student1 = Student("Артём", 25, [7, 8, 9, 10, 10, 10])
student2 = Student("Анна", 24, [2, 3, 4, 7, 8])
student3 = Student("Павел", 23, [3, 3, 2, 1, 2, 3, 3])
students = [student1, student2, student3]
  
for student in students:
    print(f"\nСтудент: {student.name}, Возраст: {student.age}")
    student.average()
