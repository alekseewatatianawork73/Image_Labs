import numpy as np
import matplotlib.pyplot as plt
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


def normal_random():
    # Сумма 12 равномерных случайных на [0, 1] минус 6
    return np.sum(np.random.rand(12)) - 6


def autoregressive_sequence(n, rho):
    # формируем нормальную последовательность
    norm_eps = [normal_random() for i in range(n)]
    seq = [norm_eps[0]]  # Первый элемент — нормальное распределение
    for i in range(1, n):
        # Авторегрессионное уравнение: x_i = rho * x_{i-1} + sqrt(1 - rho^2) * eps_{i}
        xi = rho * seq[i-1] + np.sqrt(1 - rho**2) * norm_eps[i]
        seq.append(xi)
    return np.array(seq)


def habibi_image(M, rho1, rho2):
    img = np.zeros((M, M))
    # формируем нормальную последовательность
    norm_eps = [[normal_random() for j in range(M)] for i in range(M)]
    # Начальные элементы первой строки
    img[0, 0] = norm_eps[0][0]
    for j in range(1, M):
        img[0, j] = rho1 * img[0, j-1] + np.sqrt(1 - rho1**2) * norm_eps[0][j]
    # Остальные строки
    for i in range(1, M):
        # элементы первого столбца
        img[i, 0] = rho2 * img[i-1, 0] + np.sqrt(1 - rho2**2) * norm_eps[i][0]
        # остальные элементы
        for j in range(1, M):
            img[i, j] = (rho1 * img[i, j-1] + rho2 * img[i-1, j] - rho1 * rho2 * img[i-1, j-1] +
            np.sqrt((1 - rho1**2) * (1 - rho2**2)) * norm_eps[i][j])
    return img


def graphic_autoregr():
    r = float(rho_entry.get())
    seq = autoregressive_sequence(100, r)
    fig = Figure(figsize=(7, 5))
    ax = fig.add_subplot(111)
    ax.plot(seq, color='darkred')
    # добавляем график в окно
    canvas = FigureCanvasTkAgg(fig, master=root)  # создаем виджет Canvas
    canvas.draw()  # рисуем график на Canvas
    canvas.get_tk_widget().grid(row=6, column=2, columnspan=4, padx=5, pady=5)  # добавляем Canvas в окно


def graphic_habibi():
    r1 = float(rho1_entry.get())
    r2 = float(rho2_entry.get())
    image = habibi_image(100, r1, r2)
    fig = Figure(figsize=(7, 5))
    ax = fig.add_subplot(111)
    ax.imshow(image, cmap='gray')
    # добавляем график в окно
    canvas = FigureCanvasTkAgg(fig, master=root)  # создаем виджет Canvas
    canvas.draw()  # рисуем график на Canvas
    canvas.get_tk_widget().grid(row=6, column=2, columnspan=4, padx=5, pady=5)  # добавляем Canvas в окно


root = ctk.CTk()
root.title("Имитация процессов и изображений")
root.geometry("1200x900")
root.configure(fg_color='lightblue')

rows, columns = 7, 7
for i in range(rows):
    root.rowconfigure(index=i, weight=1)
for i in range(columns):
    root.columnconfigure(index=i, weight=1)

lbl = ctk.CTkLabel(master=root)
lbl.configure(text='Выберите модель:', font=ctk.CTkFont(family='Arial', size=25, weight='bold', slant='italic'))
lbl.grid(row=0, column=2, columnspan=4, padx=10, pady=10, sticky="ew")

btn1 = ctk.CTkLabel(master=root)
btn1.configure(text="Модель Хабиби", font=ctk.CTkFont(family='Arial', size=20, weight='bold'))
btn1.grid(row=2, column=2, columnspan=2, padx=20, pady=20, sticky="nsew")
btn2 = ctk.CTkLabel(master=root)
btn2.configure(text="Линейная авторегрессионная модель", font=ctk.CTkFont(family='Arial', size=20, weight='bold'))
btn2.grid(row=2, column=4, columnspan=2, padx=20, pady=20, sticky="nsew")

lbl1 = ctk.CTkLabel(master=root)
lbl1.configure(text='Введите значение параметра ρ1:', font=ctk.CTkFont(family='Arial', size=20, weight='bold', slant='italic'))
lbl1.grid(row=3, column=2, padx=10, pady=10, sticky="ew")
lbl2 = ctk.CTkLabel(master=root)
lbl2.configure(text='Введите значение параметра ρ2:', font=ctk.CTkFont(family='Arial', size=20, weight='bold', slant='italic'))
lbl2.grid(row=4, column=2, padx=10, pady=10, sticky="ew")
rho1_entry = ctk.CTkEntry(master=root)
rho1_entry.configure(justify="center", font=ctk.CTkFont(family='Arial', size=15, weight='bold'))
rho1_entry.grid(row=3, column=3, padx=20, pady=20, sticky="ew")
rho2_entry = ctk.CTkEntry(master=root)
rho2_entry.configure(justify="center", font=ctk.CTkFont(family='Arial', size=15, weight='bold'))
rho2_entry.grid(row=4, column=3, padx=20, pady=20, sticky="ew")
lbl3 = ctk.CTkLabel(master=root)
lbl3.configure(text='Введите значение параметра ρ:', font=ctk.CTkFont(family='Arial', size=20, weight='bold', slant='italic'))
lbl3.grid(row=3, column=4, padx=10, pady=10, sticky="ew")
rho_entry = ctk.CTkEntry(master=root)
rho_entry.configure(justify="center", font=ctk.CTkFont(family='Arial', size=15, weight='bold'))
rho_entry.grid(row=3, column=5, padx=20, pady=20, sticky="ew")

btn = ctk.CTkButton(master=root)
btn.configure(text="Построить картинку", font=ctk.CTkFont(family='Arial', size=15, weight='bold'), command=graphic_habibi)
btn.grid(row=5, column=2, columnspan=2, padx=20, pady=20, sticky="ns")
btn0 = ctk.CTkButton(master=root)
btn0.configure(text="Построить график", font=ctk.CTkFont(family='Arial', size=15, weight='bold'), command=graphic_autoregr)
btn0.grid(row=5, column=4, columnspan=2, padx=20, pady=20, sticky="ns")

fig = Figure(figsize=(7, 5))
ax = fig.add_subplot(111)
# добавляем график в окно
canvas = FigureCanvasTkAgg(fig, master=root)  # создаем виджет Canvas
canvas.draw()  # рисуем график на Canvas
canvas.get_tk_widget().grid(row=6, column=2, columnspan=4, padx=5, pady=5)  # добавляем Canvas в окно

lbl7 = ctk.CTkLabel(master=root)
lbl7.configure(text='© Алексеева Татьяна, ПМбд-41', font=ctk.CTkFont(family='Arial', size=10, weight='bold', slant='italic'))
lbl7.grid(row=7, column=2, columnspan=4, padx=10, pady=10, sticky="ew")

root.mainloop()
