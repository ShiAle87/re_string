# -*- coding: utf-8 -*-
"""
Created on Fri Aug 18 10:09:34 2023

@author: Aleksei
"""

import re
import pandas as pd
import numpy as np
import shutil as shu


def ptrud(ds1):
    t = re.findall(r'\d+.\d+|\d+', str(ds1))
    t = pd.to_numeric(t)
    return t

def pdate(ds2):
    d = re.findall(r'-(\d+.\d+)', str(ds2))
    return d

def part(x):
    pp = []
    p = 0
    for i in range(0, len(x)):
        for j in range(0, len(x[i])):
            p = x[i][j]
            pp.append(p)
    pp = np.array(pp)
    return pp

# ==================================================
ds = pd.read_csv('./p_trud2.csv', sep = '\t')

ds2 = ds[['tnomer', 'id', 'p_trud', 'kom']].drop_duplicates()

dst = ds2['p_trud'].apply(ptrud)
dsd = ds2['kom'].apply(pdate)

ds2.rename(columns = {'p_trud':'pt', 'kom':'pd'}, inplace = True )

tp = ds2[['id','pt']]
dp = ds2[['id','pd']]


ds.to_csv('./p_trud_2.csv', sep = '\t')

# shu.copy("p_trud_2.csv", "//192.168.16.14/project/Ishodniki/parttrud")