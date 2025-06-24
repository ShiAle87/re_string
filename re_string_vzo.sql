SELECT row_number() over(ORDER BY TK.nomer) as npp -- № строки
	,PR.proekt as pproekt					-- Проект
	,UZ.ZAK	as uzak						-- Уч. заказ
	,SUBSTR(CH.NOMER,1,2) as ceh		-- Цех
	,TK.nomer as tnomer							-- Номер техкомплекта
	,regexp_replace(TK.NAME, '\\', '/' ) as tname                           -- Наименование техкомплекта
	,NVL(TRIM(' ' FROM (SUBSTR (SUBSTR(TK.NAME, INSTR(TK.NAME, '*', 1)+1,(INSTR(TK.NAME, '*', 1)-LENGTH(TK.NAME))+25), 1,INSTR(SUBSTR(TK.NAME, INSTR(TK.NAME, '*', 1)+1,(INSTR(TK.NAME, '*', 1)-LENGTH(TK.NAME))+25),'/',1)-2))),0) as ttrud		
	,NVL(TRIM(LEADING '`' FROM Regexp_substr(TK.NAME,'[`](\S*)')),0) as rezerv1
	,TK.TRUDOEM as ntrud		  
	,DECODE(TT.DATE_INS, NULL, '0',COUNT(TT.NOMER)) as zrn
	,DECODE(TT.DATE_INS, NULL, '0',SUM(TM.trudoem)) as ftz
	,DECODE(TT.DATE_INS, NULL, '0', VR.kod) as tsz
	,DECODE(TT.DATE_INS, NULL, '0',SUM(ROUND(TM.STOIMOST,2))) as rz
	,DECODE(TT.DATE_INS, NULL, COUNT(TT.NOMER),'0') as orn
	,DECODE(TT.DATE_INS, NULL, SUM(TM.trudoem),'0') as fto
	,DECODE(TT.DATE_INS, NULL, VR.kod, '0') as tso
	,DECODE(TT.DATE_INS, NULL, SUM(ROUND(TM.STOIMOST,2)),'0') as ro
	,TO_CHAR(TT.DATE_INS,'DD-MM-YYYY') as dzrn
	,TO_CHAR(TK.OTK_END,'DD-MM-YYYY') as opo
	,NVL(TRIM(LEADING '[' FROM Regexp_substr(TK.NAME,'[[](\S*)')),0) as rezerv2
	,DECODE(SUBSTR(TK.nomer,1,3),
							DECODE(SUBSTR(TK.nomer,1,4),'001.','001','_'), 'уч.001',
							DECODE(SUBSTR(TK.nomer,1,4),'012.','012','_'), 'уч.012',
							DECODE(SUBSTR(TK.nomer,1,4),'013.','013','_'), 'уч.013',
							DECODE(SUBSTR(TK.nomer,1,4),'015.','015','_'), 'уч.015',
							DECODE(SUBSTR(TK.nomer,1,4),'016.','016','_'), 'уч.016',
							DECODE(SUBSTR(TK.nomer,1,4),'017.','017','_'), 'уч.017',
							DECODE(SUBSTR(TK.nomer,1,4),'018.','018','_'), 'уч.018',
							DECODE(SUBSTR(TK.nomer,1,4),'019.','019','_'), 'уч.019',
							DECODE(SUBSTR(TK.nomer,1,4),'021.','021','_'), 'уч.021',
							DECODE(SUBSTR(TK.nomer,1,4),'022.','022','_'), 'уч.022',
							DECODE(SUBSTR(TK.nomer,1,4),'023.','023','_'), 'уч.023',
							DECODE(SUBSTR(TK.nomer,1,4),'025.','025','_'), 'уч.025',
                            DECODE(SUBSTR(TK.nomer,1,4),'026.','026','_'), 'уч.026',
							DECODE(SUBSTR(TK.nomer,1,4),'033.','033','_'), 'уч.033',
							DECODE(SUBSTR(TK.nomer,1,4),'041.','041','_'), 'уч.041',
							DECODE(SUBSTR(TK.nomer,1,4),'042.','042','_'), 'уч.042',
							DECODE(SUBSTR(TK.nomer,1,4),'044.','044','_'), 'уч.044',
							DECODE(SUBSTR(TK.nomer,1,4),'045.','045','_'), 'уч.045',
							DECODE(SUBSTR(TK.nomer,1,4),'046.','046','_'), 'уч.046',
							DECODE(SUBSTR(TK.nomer,1,4),'047.','047','_'), 'уч.047',
							DECODE(SUBSTR(TK.nomer,1,4),'049.','049','_'), 'уч.049',
							DECODE(SUBSTR(TK.nomer,1,4),'112.','112','_'), 'уч.112',
							DECODE(SUBSTR(TK.nomer,1,4),'114.','114','_'), 'уч.114',
							DECODE(SUBSTR(TK.nomer,1,4),'115.','115','_'), 'уч.115',
							DECODE(SUBSTR(TK.nomer,1,4),'116.','116','_'), 'уч.116',
							DECODE(SUBSTR(TK.nomer,1,4),'117.','117','_'), 'уч.117',
							DECODE(SUBSTR(TK.nomer,1,4),'118.','118','_'), 'уч.118',
							DECODE(SUBSTR(TK.nomer,1,4),'119.','119','_'), 'уч.119',
                            DECODE(SUBSTR(TK.nomer,1,4),'190.','190','_'), 'уч.190',
                            DECODE(SUBSTR(TK.nomer,1,4),'216.','216','_'), 'уч.216',
                            DECODE(SUBSTR(TK.nomer,1,4),'218.','218','_'), 'уч.218',
                            DECODE(SUBSTR(TK.nomer,1,4),'974.','974','_'), 'уч.974',
							DECODE(SUBSTR(TK.nomer,1,3),'01-','01-','_'), 'эт.01',
							DECODE(SUBSTR(TK.nomer,1,3),'02-','02-','_'), 'эт.02',
							DECODE(SUBSTR(TK.nomer,1,3),'03-','03-','_'), 'эт.03',
							DECODE(SUBSTR(TK.nomer,1,3),'04-','04-','_'), 'эт.04',
							DECODE(SUBSTR(TK.nomer,1,3),'05-','05-','_'), 'эт.05',
							DECODE(SUBSTR(TK.nomer,1,3),'06-','06-','_'), 'эт.06',
							DECODE(SUBSTR(TK.nomer,1,3),'07-','07-','_'), 'эт.07',
							DECODE(SUBSTR(TK.nomer,1,3),'08-','08-','_'), 'эт.08',
                            DECODE(SUBSTR(TK.nomer,1,3),'09-','09-','_'), 'эт.09',
                            DECODE(SUBSTR(TK.nomer,1,3),'13-','13-','_'), 'эт.13',
							DECODE(SUBSTR(TK.nomer,1,4),'К01-','К01','_'), 'К01'
			,DECODE(SUBSTR(TK.nomer,-5,5),
									DECODE(SUBSTR(TK.nomer,-5,5),'эт.89','эт.89','_'), 'эт.89',
									DECODE(SUBSTR(TK.nomer,-5,5),'эт.90','эт.90','_'), 'эт.90'
									,'Х')
				) as uch
 	, NVL(Regexp_substr(TK.TEXKOMPL_COMMENT,'[[](\S*)'), '[0.00]-00.00') as kom
    , TK.texkompl_id as ID
FROM 
	TX_TEXKOMPL TK
	LEFT JOIN TRONIX_TTN TT ON TK.TEXKOMPL_ID = TT.TEXKOMPL_TEXKOMPL_ID_NAR
	LEFT JOIN TRONIX_TTN_MAT TM ON TT.TTN_ID = TM.TTN_TTN_ID
	LEFT JOIN FEB_ZAKAZ UZ ON TK.UZAK_UZAK_ID = UZ.NN
	LEFT JOIN TX_VID_RABOT VR ON TM.vid_rabot_vid_rabot_id = VR.vid_rabot_id
	LEFT JOIN TRONIX_project_list PR ON TK.PROJECT_PROJECT_ID = PR.PROJECT_ID
	LEFT JOIN KADRY_DEP CH ON TK.DEP_DEP_ID = CH.DEP_ID
WHERE PR.proekt IN ('ВЗО', 'СР')
    OR PR.proekt LIKE 'ВРЗ%'
	AND TT.date_anul_nar IS null
	AND TK.TYPE_TEX_TYPE_TEX_ID NOT IN ('11','13','12')
    AND CH.NOMER NOT IN ('ХСЗ')
GROUP BY PR.proekt, UZ.ZAK, TK.nomer, TK.NAME, TT.DATE_INS, TK.OTK_END, CH.NOMER, TK.TRUDOEM, VR.kod, TK.TEXKOMPL_COMMENT, TK.texkompl_id
ORDER BY TK.NOMER, CH.NOMER