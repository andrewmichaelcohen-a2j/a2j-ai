import sys,hashlib,re
t=open(sys.argv[1],encoding='utf-8').read()
t=re.sub(r'\s+',' ',t.replace(' ',' ')).strip()
print(len(t),hashlib.sha256(t.encode()).hexdigest())
