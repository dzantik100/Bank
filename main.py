import tkinter as tk
from tkinter import ttk, messagebox

# Разработайте приложение для учёта и обработки заявок на кредит в банке.
# В главном окне отображается список доступных кредитных продуктов (название, процентная ставка,
# максимальная сумма кредита). 
# При выборе кредитного продукта открывается дополнительное окно,
# где можно ввести данные клиента (ФИО, запрашиваемая сумма, срок кредита).
# После подтверждения заявка добавляется в список рассмотрения,
# а оставшийся лимит по данному продукту уменьшается.
# В главном окне есть кнопка ПРОВЕРКА, при нажатии на которую отображаются только те заявки,
# срок рассмотрения которых превышает 3 дня (по ним нужно принять решение или связаться с клиентом).


class CreditProduct():
    def __init__(self,name,rate,max_amount,limit):
        self.name=name
        self.rate=rate
        self.max_amount=max_amount
        self.limit-limit
        def can_issue(self, amount):
            return 0 < amount <= self.max_amount and amount <= self.limit

        def decrease_limit(self, amount):
            self.limit -= amount
        def info(self):
            mx = f"{self.max_amount:,.0f}".replace(",", " ")
            lim = f"{self.limit:,.0f}".replace(",", " ")
            return f"{self.name} — {self.rate}%, макс. {mx} ₽, свободно {lim} ₽"
    pass
"https://github.com/dzantik100/Bank.git"





class MainWindow(tk.Tk):


    def __init__(self):
        super().__init__()
        self.title("Банк — учёт заявок на кредит")
        self.geometry("760x420")

        self.products = [
            CreditProduct("Потребительский кредит", 15.9, 3_000_000, 3_000_000),
            CreditProduct("Автокредит", 12.5, 2_000_000, 1_500_000),
            CreditProduct("Ипотека", 8.9, 15_000_000, 12_000_000),
            CreditProduct("Микрозайм", 29.9, 100_000, 60_000),
        ]

        self._build_ui()
        self._fill_products()

    def _build_ui(self):
        ttk.Label(self, text="Кредитные продукты",
                  font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=(10, 0))

        columns = ("name", "rate", "max", "limit")
        self.products_tree = ttk.Treeview(self, columns=columns, show="headings")
        headers = ("Название", "Ставка, %", "Макс. сумма, ₽", "Свободный лимит, ₽")
        widths = (280, 100, 170, 190)
        for col, text, width in zip(columns, headers, widths):
            self.products_tree.heading(col, text=text)
            self.products_tree.column(col, width=width,
                                      anchor="w" if col == "name" else "e")
        self.products_tree.pack(fill="both", expand=True, padx=10, pady=5)


    def _fill_products(self):
        self.products_tree.delete(*self.products_tree.get_children())
        for product in self.products:
            max_rub = f"{product.max_amount:,.0f}".replace(",", " ")
            limit_rub = f"{product.limit:,.0f}".replace(",", " ")
            self.products_tree.insert("", "end", values=(
                product.name, f"{product.rate} %", max_rub, limit_rub,
            ))


if __name__ == "__main__":
    MainWindow().mainloop()
