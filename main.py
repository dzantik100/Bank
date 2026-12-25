import tkinter

# Разработайте приложение для учёта и обработки заявок на кредит в банке.
# В главном окне отображается список доступных кредитных продуктов (название, процентная ставка,
# максимальная сумма кредита). 
# При выборе кредитного продукта открывается дополнительное окно,
# где можно ввести данные клиента (ФИО, запрашиваемая сумма, срок кредита).
# После подтверждения заявка добавляется в список рассмотрения,
# а оставшийся лимит по данному продукту уменьшается.
# В главном окне есть кнопка ПРОВЕРКА, при нажатии на которую отображаются только те заявки,
# срок рассмотрения которых превышает 3 дня (по ним нужно принять решение или связаться с клиентом).


class CrreditProduct():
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
https://github.com/dzantik100/Bank.git