# -*- coding: utf-8 -*-
"""
Created on Mon Apr  3 09:26:31 2023

@author: Aleksei
"""
import re
import pandas as pd
import numpy as np
import shutil as shu

def part(t):
    a = []
    lt1 = len(t)
    for i in range(0, lt1):
        lt2 = len(t[i])
        for j in range(0, lt2):
            pt = (t[i][j])
            a.append(pt)
    b = pd.DataFrame(a)
    return b


ds = pd.read_csv('./p_trud2.csv', sep = '\t')

ds1 = ds['p_trud']
p = []
c = []
for i in ds1:
    t1 = re.findall(r'\d+.\d+|\d+', str(i))
    tcount = len(t1)
    t1 = pd.to_numeric(t1)

    p.append(t1)
    c.append(tcount)

ds.insert(25, 'pt', p)
# ds.insert(26, 'count', c)

ds2 = ds['kom']
d = []
for k in ds2:
    k1 = re.findall(r'-(\d+.\d+)', str(k))
    
    d.append(k1)

t = ds['pt']
b = part(t)

dd = part(d)

df_t = pd.DataFrame(np.repeat(ds.values, c, axis = 0))

df_t.columns = ds.columns

df_t.insert(27, 'tt', b)
df_t.insert(28, 'mm/yyyy', dd)

df_t.to_csv('./p_trud_2.csv', sep = '\t')

shu.copy("p_trud_2.csv", "//192.168.16.14/project/Ishodniki/parttrud")
# join_ds.to_excel('./p_trud3.xlsx', sheet_name = 'p_trud', index = True)