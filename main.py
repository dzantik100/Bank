import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta


class CreditProduct:

    def __init__(self, name, rate, max_amount, limit):
        self.name = name
        self.rate = rate
        self.max_amount = max_amount
        self.limit = limit

    def can_issue(self, amount):
        return 0 < amount <= self.max_amount and amount <= self.limit

    def decrease_limit(self, amount):
        if self.can_issue(amount):
            self.limit -= amount
            return True
        return False


class CreditApplication:

    def __init__(self, product, client_name, amount, term_months, created=None):
        self.product = product
        self.client_name = client_name
        self.amount = amount
        self.term_months = term_months
        self.created = created or datetime.now()
        self.status = "На рассмотрении"

    def days_in_review(self):
        return (datetime.now() - self.created).days


class ApplicationWindow(tk.Toplevel):

    def __init__(self, master, product):
        super().__init__(master)
        self.product = product
        self.title(f"Заявка — {product.name}")
        self.geometry("380x260")
        self.grab_set()  # окно модальное

        ttk.Label(self, text=f"Продукт: {product.name}, ставка {product.rate}%").pack(pady=(15, 5))

        self.entries = {}
        for key, label in (("fio", "ФИО клиента"),
                           ("amount", "Запрашиваемая сумма, ₽"),
                           ("term", "Срок кредита, мес.")):
            ttk.Label(self, text=label).pack(anchor="w", padx=15)
            entry = ttk.Entry(self)
            entry.pack(fill="x", padx=15, pady=(0, 8))
            self.entries[key] = entry

        ttk.Button(self, text="Подтвердить заявку",
                   command=self.confirm).pack(pady=10)

    def confirm(self):
        fio = self.entries["fio"].get().strip()
        try:
            amount = float(self.entries["amount"].get().replace(" ", ""))
            term = int(self.entries["term"].get())
        except ValueError:
            messagebox.showwarning("Ошибка", "Сумма и срок должны быть числами", parent=self)
            return
        if not fio:
            messagebox.showwarning("Ошибка", "Введите ФИО клиента", parent=self)
            return
        if not self.product.can_issue(amount):
            messagebox.showwarning("Отказ",
                                   f"Сумма больше доступного лимита ({self.product.limit:,.0f} ₽)".replace(",", " "),
                                   parent=self)
            return

        self.product.decrease_limit(amount)
        app = CreditApplication(self.product, fio, amount, term)
        self.master.add_application(app)  
        self.destroy()


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Банк — учёт заявок на кредит")
        self.geometry("860x560")

        self.products = [
            CreditProduct("Потребительский кредит", 15.9, 3_000_000, 3_000_000),
            CreditProduct("Автокредит", 12.5, 2_000_000, 1_500_000),
            CreditProduct("Ипотека", 8.9, 15_000_000, 12_000_000),
            CreditProduct("Микрозайм", 29.9, 100_000, 60_000),
        ]
        self.applications = []
        self._add_demo_data()

        self._build_ui()
        self._fill_products()
        self._fill_applications(self.applications)

    def _add_demo_data(self):
        # Две старые заявки, чтобы кнопка ПРОВЕРКА что-то показывала
        self.applications.append(CreditApplication(
            self.products[0], "Иванов Иван Иванович", 500_000, 24,
            created=datetime.now() - timedelta(days=5)))
        self.applications.append(CreditApplication(
            self.products[1], "Петрова Анна Сергеевна", 900_000, 36,
            created=datetime.now() - timedelta(days=4)))
        self.products[0].decrease_limit(500_000)
        self.products[1].decrease_limit(900_000)

    def _build_ui(self):
        ttk.Label(self, text="Кредитные продукты",
                  font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=(10, 0))

        columns = ("name", "rate", "max", "limit")
        self.products_tree = ttk.Treeview(self, columns=columns, show="headings", height=5)
        headers = ("Название", "Ставка, %", "Макс. сумма, ₽", "Свободный лимит, ₽")
        widths = (280, 90, 160, 180)
        for col, text, width in zip(columns, headers, widths):
            self.products_tree.heading(col, text=text)
            self.products_tree.column(col, width=width, anchor="w" if col == "name" else "e")
        self.products_tree.pack(fill="x", padx=10, pady=5)
        self.products_tree.bind("<Double-1>", self.open_application_window)

        ttk.Button(self, text="Оформить заявку на выбранный продукт",
                   command=self.open_application_window).pack(pady=5)

        ttk.Label(self, text="Заявки на рассмотрении",
                  font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=(10, 0))

        app_columns = ("fio", "product", "amount", "term", "days", "status")
        self.apps_tree = ttk.Treeview(self, columns=app_columns, show="headings", height=6)
        app_headers = ("ФИО", "Продукт", "Сумма, ₽", "Срок, мес.", "Дней в рассмотрении", "Статус")
        app_widths = (200, 190, 120, 90, 130, 130)
        for col, text, width in zip(app_columns, app_headers, app_widths):
            self.apps_tree.heading(col, text=text)
            self.apps_tree.column(col, width=width)
        self.apps_tree.pack(fill="both", expand=True, padx=10, pady=5)

        buttons = ttk.Frame(self)
        buttons.pack(pady=5)
        ttk.Button(buttons, text="ПРОВЕРКА", command=self.check_overdue).pack(side="left", padx=5)
        ttk.Button(buttons, text="Показать все", command=lambda: self._fill_applications(self.applications)).pack(side="left", padx=5)
        ttk.Button(buttons, text="Одобрить выбранную", command=lambda: self.decide("Одобрена")).pack(side="left", padx=5)
        ttk.Button(buttons, text="Отказать выбранной", command=lambda: self.decide("Отказано")).pack(side="left", padx=5)

    def open_application_window(self, event=None):
        selected = self.products_tree.selection()
        if not selected:
            messagebox.showinfo("Внимание", "Выберите кредитный продукт в таблице")
            return
        product = self.products[self.products_tree.index(selected[0])]
        ApplicationWindow(self, product)


    def _fill_products(self):
        self.products_tree.delete(*self.products_tree.get_children())
        for p in self.products:
            mx = f"{p.max_amount:,.0f}".replace(",", " ")
            lim = f"{p.limit:,.0f}".replace(",", " ")
            self.products_tree.insert("", "end", values=(p.name, f"{p.rate} %", mx, lim))

    def _fill_applications(self, apps):
        self.apps_tree.delete(*self.apps_tree.get_children())
        for a in apps:
            self.apps_tree.insert("", "end", values=(
                a.client_name, a.product.name,
                f"{a.amount:,.0f}".replace(",", " "),
                a.term_months, a.days_in_review(), a.status))

    def add_application(self, app):
        self.applications.append(app)
        self._fill_applications(self.applications)
        self._fill_products()

    def check_overdue(self):
        overdue = [a for a in self.applications if a.days_in_review() > 3]
        self._fill_applications(overdue)
        if not overdue:
            messagebox.showinfo("ПРОВЕРКА", "Заявок со сроком рассмотрения более 3 дней нет")

    def decide(self, status):
        selected = self.apps_tree.selection()
        if not selected:
            messagebox.showinfo("Внимание", "Выберите заявку в таблице")
            return
        app = self.applications[self.apps_tree.index(selected[0])]
        app.status = status
        if status == "Отказано":
            app.product.limit += app.amount
        self._fill_applications(self.applications)
        self._fill_products()


if __name__ == "__main__":
    MainWindow().mainloop()
