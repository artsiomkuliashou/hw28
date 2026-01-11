class Bank_account:
  def __init__(self, num_acc, username, balance):
    self.num_acc = int(num_acc)
    self.username = username
    self.balance = int(balance)

  def withdrawal(self, amount):
    if amount > self.balance:
      print(f"not enough money")
    else:
      self.balance -= amount
      print (f"Со счета {self.num_acc} снято {amount} рублей")

  def deposit(self, amount):
    self.balance += amount
    print (f"На счет {self.num_acc} внесено {amount} рублей")


acc1 = Bank_account(123, "Артём", 100)
acc2 = Bank_account(456, "Виктор", 200)

print (f"\nНомер счета - {acc1.num_acc}\nВладелец - {acc1.username}\nначальный баланс - {acc1.balance}")
acc1.deposit(50)
acc1.withdrawal(40)
acc1.withdrawal(200)
print (f"текущий баланс - {acc1.balance}")

print (f"\nНомер счета - {acc2.num_acc}\nВладелец - {acc2.username}\nначальный баланс - {acc2.balance}")
acc2.deposit(50)
acc2.withdrawal(40)
acc2.withdrawal(200)
print (f"текущий баланс - {acc1.balance}")
