# Une número y unidad con espacio duro (24 h, 10 %, 80 €, 150 km…) para que no se partan en dos líneas.
import json,re,glob,sys
RX=re.compile(r'(?<=\d) (?=(?:h|%|€|km|días|plazas|CV|años|personas|horas)(?![\w]))')
def fix(o):
    if isinstance(o,dict): return {k:fix(v) for k,v in o.items()}
    if isinstance(o,list): return [fix(v) for v in o]
    if isinstance(o,str): return RX.sub(' ',o)
    return o
n=0
for f in sys.argv[1:]:
    d=json.load(open(f,encoding='utf8'));s0=json.dumps(d,ensure_ascii=False);d=fix(d);s1=json.dumps(d,ensure_ascii=False)
    n+=s1.count(' ')-s0.count(' ');open(f,'w',encoding='utf8').write(s1)
print('espacios duros añadidos:',n)
