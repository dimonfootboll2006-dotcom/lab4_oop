# -*- coding: utf-8 -*-
"""
Редактор Spyder

Это временный скриптовый файл.
"""

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance  # приватное поле
    
    def get_balance(self):
        return self.__balance

first_acc_number = "687987"
first_acc_balance = 676
first_acc = BankAccount(first_acc_number, first_acc_balance)