import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

# Визначення функції
def f(x):
    return x**2

# Межі інтегрування
a = 0
b = 2

# Метод Монте-Карло
def monte_carlo_integration(func, a, b, n_points=100000):
    x_random = np.random.uniform(a, b, n_points)
    y_random = func(x_random)
    integral = (b - a) * np.mean(y_random)
    return integral

# Обчислюємо інтеграл методом Монте-Карло
mc_result = monte_carlo_integration(f, a, b)
print(f"Інтеграл методом Монте-Карло: {mc_result}")

# Обчислюємо інтеграл аналітично за допомогою scipy.quad
quad_result, quad_error = spi.quad(f, a, b)
print(f"Інтеграл методом quad: {quad_result}, оцінка помилки: {quad_error}")

# ===== Графік =====
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()
ax.plot(x, y, 'r', linewidth=2)

# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y)+0.1])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title(f'Графік інтегрування f(x) = x^2 від {a} до {b}')
plt.grid()
plt.show()
