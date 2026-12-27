import re,unicodedata
nz=lambda s:re.sub(r"-+","-",re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFD",s.lower().replace("ß","ss").replace("ø","o").replace("ł","l").replace("'","").replace("&"," and ")).encode("ascii","ignore").decode())).strip("-")
