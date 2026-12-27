import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Convertit les paquets binaires en JSON (base64), seul format servi partout.
import base64,json,struct,glob,os
A=ROOT+"/app/"; b6=lambda b:base64.b64encode(b).decode()
for f in glob.glob(A+"data/p*.bin"):
    b=open(f,"rb").read(); n=struct.unpack_from("<I",b)[0]; o=struct.unpack_from(f"<{n+1}I",b,4); s=4+(n+1)*4
    open(f[:-4]+".json","w").write("[\n"+",\n".join('"'+b6(b[s+o[i]:s+o[i+1]])+'"' for i in range(n))+"\n]"); os.rename(f,A+"../build/bin/data_"+os.path.basename(f))
for f in glob.glob(A+"geo/*.bin"):
    b=open(f,"rb").read(); open(f[:-4]+".json","w").write("[\n"+",\n".join('"'+b6(b[i:i+300000])+'"' for i in range(0,len(b),300000))+"\n]"); os.rename(f,A+"../build/bin/geo_"+os.path.basename(f))
