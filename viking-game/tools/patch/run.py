import sys,glob
s=open('base.html',encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    if n!=cnt: raise SystemExit(f'count {n}!={cnt} for: {old[:90]!r}')
    s=s.replace(old,new)
def region(a,b,new,keep_b=True):
    global s
    i=s.index(a); j=s.index(b,i)
    assert s.count(a)==1, a[:60]
    s=s[:i]+new+(s[j:] if keep_b else s[j+len(b):])
for f in sorted(glob.glob('patch/p*.py')):
    exec(open(f,encoding='utf-8').read())
    print('applied',f)
open('fjordheim.html','w',encoding='utf-8').write(s)
