from datetime import datetime

class Goal:
    def __init__(self, name, total, category):
        self.name = name
        self.total = total
        self.balance = 0
        self.category = category
        self.status = "в процессе"
        self.history = []
        self.deadline = None

    def add_money(self, amount):

        if self.balance + amount > self.total:
            print("Нельзя превысить сумму цели")
            return

        self.balance += amount

        self.history.append(f"{datetime.now()} +{amount}")
        self.check_status()
        self.notification()

    def remove_money(self, amount):

        if amount > self.balance:
            print("Недостаточно средств")
            return

        self.balance -= amount

        self.history.append(f"{datetime.now()} -{amount}")

    def progress(self):

        return round(self.balance / self.total * 100,2)

    def check_status(self):

        if self.balance >= self.total:
            self.status = "выполнена"

    def notification(self):

        percent = self.progress()

        if percent >= 50:
            print(f"Поздравляем! Цель {self.name} выполнена на {percent}%")

    def show(self):

        print("\n--- Цель ---")
        print("Название: ", self.name)
        print("Категория: ", self.category)
        print("Баланс: ", self.balance)
        print("Сумма: ", self.total)
        print("Прогресс: ", self.progress(), "%")
        print("Статус: ", self.status)

goals = []

def add_goal():

    name = input("Название цели: ")
    total = int(input("Сколько нужно накопить: "))
    category = input("Категория (Работа/Здоровье/Другое): ")
    goal = Goal(name,total,category)
    goals.append(goal)
    print("Цель добавлена")

def show_goals():

    if not goals:
        print("Целей нет")
        return

    for i, goal in enumerate(goals):

        print("\nНомер:", i)

        goal.show()

def change_balance():

    show_goals()
    index = int(input("Выберите цель: "))
    goal = goals[index]
    print("""1 - добавить деньги2 - снять деньги""")
    choice = input()
    amount = int(input("Сумма: "))
    if choice == "1":
        goal.add_money(amount)
    elif choice == "2":
        goal.remove_money(amount)

def delete_goal():

    show_goals()
    index = int(input("Номер цели: "))
    goals.pop(index)
    print("Цель удалена")

def total_progress():

    if not goals:
        return

    current = 0
    total = 0

    for goal in goals:

        current += goal.balance
        total += goal.total

    result = round(current / total * 100,2)

    print("Общий прогресс:",result,"%")

def suggest_date(goal):

    if goal.balance == 0:

        return "Недостаточно данных"

    remaining = goal.total - goal.balance

    print("Осталось накопить:",remaining)

while True:

    print("""
         
КОПИЛКА

1. Добавить цель
2. Посмотреть цели
3. Изменить баланс
4. Удалить цель
5. Общий прогресс
6. Выход

""")

    command = input("Выберите действие: ")

    if command == "1":
        add_goal()

    elif command == "2":
        show_goals()

    elif command == "3":
        change_balance()

    elif command == "4":
        delete_goal()

    elif command == "5":
        total_progress()

    elif command == "6":
        print("До свидания!")
        break

    else:
        print("Нет такой команды")