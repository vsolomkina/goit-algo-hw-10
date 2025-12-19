# Завдання 1: Оптимізація виробництва
from pulp import LpMaximize, LpProblem, LpVariable, lpSum, value

# Створюємо модель для максимізації
model = LpProblem(name="drink_production", sense=LpMaximize)

# Змінні: кількість одиниць напоїв
lemonade = LpVariable(name="Lemonade", lowBound=0, cat='Integer')
fruit_juice = LpVariable(name="FruitJuice", lowBound=0, cat='Integer')

# Обмеження ресурсів
model += (2 * lemonade + 0 * fruit_juice <= 100, "Water_constraint_Lemonade")
model += (1 * lemonade + 0 * fruit_juice <= 50, "Sugar_constraint")
model += (1 * lemonade + 0 * fruit_juice <= 30, "LemonJuice_constraint")
model += (1 * fruit_juice + 0 * lemonade <= 40, "FruitPuree_constraint")
model += (1 * lemonade + 1 * fruit_juice <= 100, "Water_constraint_total")  # Загальна вода

# Правильніше перерахувати обмеження по ресурсах:
# Вода: 2*lemonade + 1*fruit_juice <= 100
# Цукор: 1*lemonade <= 50
# Лимонний сік: 1*lemonade <= 30
# Фруктове пюре: 2*fruit_juice <= 40

model = LpProblem(name="drink_production", sense=LpMaximize)

# Змінні
lemonade = LpVariable(name="Lemonade", lowBound=0, cat='Integer')
fruit_juice = LpVariable(name="FruitJuice", lowBound=0, cat='Integer')

# Обмеження
model += 2*lemonade + 1*fruit_juice <= 100, "Water"
model += 1*lemonade <= 50, "Sugar"
model += 1*lemonade <= 30, "LemonJuice"
model += 2*fruit_juice <= 40, "FruitPuree"

# Цільова функція: максимізувати загальну кількість продуктів
model += lemonade + fruit_juice, "TotalProducts"

# Розв'язуємо задачу
status = model.solve()

# Виводимо результат
print(f"Статус розв'язку: {model.status}, {model.solver}")
print(f"Кількість Лимонаду: {lemonade.value()}")
print(f"Кількість Фруктового соку: {fruit_juice.value()}")
print(f"Максимальна загальна кількість продуктів: {value(model.objective)}")
