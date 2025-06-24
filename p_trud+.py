# -*- coding: utf-8 -*-
"""
Created on Thu Jul 20 16:13:59 2023

@author: Aleksei
"""

# import re
import shutil as shu
import pandas as pd
# import numpy as np

ds1 = pd.read_csv('./p_trud3.csv', sep = '\t')

ds2 = pd.read_csv('./2023_07_21_TNK.csv', sep = '\t')
ds2.columns = ['uzak', 'ceh', 'tnomer', 'ntn', 'nsp', 'check', 'sup', 'sum_n']

ds3 = ds2.query('sup == "Сангова Алиса Александровна" & check == "Да"')

dsf = pd.merge(ds1, ds3, how = 'left', on = ['tnomer'])
print(dsf.head(10))

dsf.to_csv('./tnk_.csv', sep = '\t', quotechar = ' ', index = False)
shu.copy("tnk_.csv", "//192.168.16.14/project/Ishodniki/parttrud")
