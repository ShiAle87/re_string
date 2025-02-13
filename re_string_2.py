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
    b1 = re.sub(r',', '.', str(f))
    b2 = re.sub(r' ', '', b1)
    b = float(b2)
    return b

def group_idx(s):
    seven_letter = {'.1':'100',
                    '.2':'200',
                    '.3':'300',
                    '.4':'400',
                    '.5':'500',
                    '.6':'600',
                    '.7':'700',
                    '.8':'800',
                    '.9':'900'
                    }
    if s[6:8] in seven_letter:
        ss = seven_letter[s[6:8]]
    else:
        ss = 'X'
    return ss

with open('re_string.sql', 'r', encoding = 'UTF-8') as query:
    q1 = query.read()
    # print(q1)

# ==============================
data_set = pd.read_sql(q1, engine)
# data_set.to_excel('./p_trud.xlsx', sheet_name = 'p_trud', index = False)
data_set.to_csv('./p_trud.csv', sep = '\t', index = False)

# dsf = pd.read_excel('./p_trud.xlsx')
dsf = pd.read_csv('./p_trud.csv', sep = '\t')

a = dsf['kom']

count = 0
count2 = 0
trud = []
otch = []
sum_trud = []
for i in a:
    li1 = str(re.findall(r'\[\d+,\d+\]|\[\d+\]|\[\d+.\d+\]', a[count]))
    li1 = re.sub(r',', '.', li1)
    li1 = re.findall(r'\d+.\d+|\d+', li1)
    result1 = pd.to_numeric(li1)
    trud.append(result1)
    sum_trud.append(sum(result1))
    count += 1
for j in a:
    li2 = str(re.findall(r'\-(\d+.\d+)\;', a[count2]))
    otch.append(li2)
    count2 += 1

data_set['ttrud'] = dsf['ttrud'].apply(comma)
data_set['ftz'] = dsf['ftz'].apply(comma)
data_set['rz'] = dsf['rz'].apply(comma)

data_set.insert(23, 'p_trud', trud)
data_set.insert(24, 'sum', sum_trud)
data_set.insert(25, 'otch', otch)

data_set['group'] = data_set['tnomer'].apply(group_idx)

# data_set.to_excel('./p_trud.xlsx', sheet_name = 'p_trud', index = False)
data_set.to_csv('./p_trud2.csv', sep = '\t', quotechar = ' ', index = False)
# shu.copy("p_trud2.csv", "//Filesrv/project/Ishodniki/parttrud")
# ==============================
