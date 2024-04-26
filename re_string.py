# -*- coding: utf-8 -*-
"""
Created on Tue Feb 28 08:13:36 2023

@author: Aleksei
"""

import re

string = 'Пример строки |[12.5]-02.2023;[170]-02.2023;[1,7]-03.2023;[25]-03.2023;'


def re_string_trud(string):
    li = str(re.findall(r'\[\d+,\d+\]|\[\d+\]|\[\d+.\d+\]', string))
    li = re.sub(r',', '.', li)
    li = re.findall(r'\d+.\d+|\d+', li)
    print(li)
    sum_trud = 0
 
    for i in range(0, len(li)):
        result = float(li[i])
        # print(result, '-->', type(result))
        print(result)
        sum_trud += result
    
    return 'Итого: ' + str(sum_trud)


def re_string_date(string):
    li = str(re.findall(r'\-\d+.\d+\;', string))
    li = re.sub(r'\-|\;', '', li)
    li = re.findall(r'\d+.\d+', li)
    print(li)
    
    for i in range(0, len(li)):
        print(li[i])
    
    return li

def re_string(string):
    re1 = str(re_string_trud(string))
    re2 = str(re_string_date(string))

    return (re1 + '|' + re2)


# ==============================
print(re_string_trud(string))
print(re_string_date(string))

# print(re_string(string))