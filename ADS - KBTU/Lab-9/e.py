d=open(0).read().split();o=[]
for s,k in zip(d[1::2],d[2::2]):
 p=[0]*len(s)
 for i in range(1,len(s)):
  j=p[i-1]
 while j and s[i]!=s[j]:
  j=p[j-1]
  p[i]=j+(s[i]==s[j])
  o.append(len(s)+(int(k)-1)*(len(s)-p[-1]))
print(*o,sep="\n")