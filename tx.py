# -*- coding: utf-8 -*-
"""
Created on Tue Jul 18 16:42:26 2023

@author: Aleksei
"""

# import re
# import shutil as shu
import pandas as pd

from sqlalchemy import create_engine
engine = create_engine("oracle+cx_oracle://08358:11091807@trokha/orcl")

# SQL-запрос
query = """
SELECT level
	||'|'||length(ltrim(SYS_CONNECT_BY_PATH(tbl.rn,'.'),'.'))
	||'|'||lpad('-', level, '-')
	||'|'||ltrim(SYS_CONNECT_BY_PATH(tbl.rn,'.'),'.')
	||'|'||PR.proekt							-- Проект
	||'|'||PR.ZAVN								-- Заводской номер
	||'|'||UZ.ZAK								-- Учетный заказ
	||'|'||TX.nomer
	||'|'||TP.kod								-- Тип ПУE
	||'|'||TX.name
FROM tx_texkompl TX
	,TRONIX_project_list PR
	,FEB_ZAKAZ UZ
	,NORDSY.TYPE_TEX TP
	,(select texkompl_id,row_number() over(partition by texkompl_texkompl_id order by name,texkompl_texkompl_id desc) rn
	from tx_texkompl) tbl
WHERE TX.PROJECT_PROJECT_ID = PR.PROJECT_ID(+)
	AND TX.UZAK_UZAK_ID = UZ.NN(+)
	AND PR.proekt = 'ВЗО'
	AND TX.TYPE_TEX_TYPE_TEX_ID = TP.TYPE_TEX_ID(+)
	AND TP.type_tex_id IN('11','12','7','8')
	AND tbl.texkompl_id IN (TX.texkompl_id)
START WITH TX.texkompl_texkompl_id is null
CONNECT BY PRIOR TX.texkompl_id = TX.texkompl_texkompl_id
ORDER SIBLINGS BY PR.project, tbl.rn
"""
#=========================

ds = pd.read_sql(query, engine)
ds.to_csv('./tx.csv', sep = '|', quotechar = ' ', index = False)

dsf = pd.read_csv('./tx.csv', sep = '|', quotechar = ' ')
print(dsf.head(10))

