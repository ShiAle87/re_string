# -*- coding: utf-8 -*-
"""
Created on Tue Aug 22 15:25:48 2023

@author: Aleksei
"""

import re
import shutil as shu
import pandas as pd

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

ds = pd.read_csv('./p_trud2.csv', sep = '\t')

ds['group'] = ds['tnomer'].apply(group_idx)

