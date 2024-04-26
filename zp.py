# -*- coding: utf-8 -*-
"""
Created on Wed Mar 15 13:22:00 2023

@author: Aleksei
"""
oklad = 25700

# oklad = input('Введите оклад: ')
# oklad = float(oklad)
pers = oklad * 0.5
stim = (oklad + pers) * 0.4

raion = (oklad + pers + stim) * 0.3
sever = raion

zp = ((oklad + pers + stim + raion + sever)) * 0.87
print(oklad, pers, stim, raion, sever, zp)

oklad2 = 65000
raion2 = oklad * 0.3
sever2 = raion2

zpsber = (oklad2 + raion2 + sever2) * 0.87
print(zpsber)

"""
оклад
персоналка  - % от оклада
стим  - % от оклад + персоналка
район - % от оклада + персоналка + стим
"""

# a = [26544.19,28200,26244.50,24084.69,25567.13,21034.47,21089.93,22945.61]
# print(sum(a))
# print(sum(a) / len(a))


# god2021 = [2475, 1800, 1300, 1100, 1100]
# god2022 = [26750, 4450, 2605, 4881, 4203, 7300, 10000, 1100, 1500]

# print('Вычет за 2021 год:', sum(god2021))
# print('Вычет за 2022 год:', sum(god2022))