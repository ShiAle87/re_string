# -*- coding: utf-8 -*-
"""
Created on Tue Feb 28 08:13:36 2023

@author: Aleksei
"""

import re
import shutil as shu
import pandas as pd

from sqlalchemy import create_engine
engine = create_engine("oracle+cx_oracle://08358:11091807@trokha/orcl")

def comma(f):
    b = []
    count = 0
    for j in f:
        b1 = re.sub(r',', '.', str(f[count]))
        b.append(b1)
        # b.append(float(b1))
        count += 1
    return b

with open('re_string_vzo.sql', 'r', encoding = 'UTF-8') as query:
    q1 = query.read()


# ==============================
data_set = pd.read_sql(q1, engine)
data_set.to_csv('./p_trud_vzo.csv', sep = '\t', quotechar = ' ', index = False)

dsf = pd.read_csv('./p_trud_vzo.csv', sep = '\t', quotechar = ' ',)

a = dsf['kom']

count = 0
count2 = 0
trud = []
otch = []
sum_trud = []
for i in a:
    li1 = str(re.findall(r'(\[\d+,\d+\]|\[\d+\]|\[\d+.\d+\])', a[count]))
    li1 = re.sub(r',', '.', li1)
    li1 = re.findall(r'\d+.\d+|\d+', li1)
    result1 = pd.to_numeric(li1)
    # lr = len(result1)
    # print(lr)
    trud.append(result1)
    sum_trud.append(sum(result1))
    count += 1
for j in a:
    li2 = str(re.findall(r'\-\d+.\d+\;', a[count2]))
    li2 = re.sub(r'\-|\;', '', li2)
    otch.append(li2)
    count2 += 1

f = dsf['ttrud']
ttrud = comma(f)

f = dsf['ftz']
ftz = comma(f)

f = dsf['rz']
rz = comma(f)

data_set['ttrud'] = ttrud
data_set['ftz'] = ftz
data_set['rz'] = rz

data_set.insert(23, 'p_trud', trud)
data_set.insert(24, 'sum', sum_trud)
data_set.insert(25, 'otch', otch)

data_set.to_csv('./p_trud_vzo2.csv', sep = '\t', quotechar = ' ', index = False)
#shu.copy("p_trud_vzo2.csv", "//192.168.16.14/project/Ishodniki/parttrud")
# ==============================