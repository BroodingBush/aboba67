with open("2/counts.tsv", "r") as file:
    #r-read - чтение файла
    content = file.read()
    lines=content.splitlines()
#print(lines)
# /n /t итд это спец символы (считаются при подсчёте символовв, /t = tab

s={}
for line in lines:
    pr=line.split()
    n=pr[0]
    s[n]=[float(pr[1]), float(pr[2])]

with open("2/lengths.tsv", "r") as file:
    content = file.read()
    lines = content.splitlines()

for line in lines:
    lh = line.split()
    n=lh[0]
    s[n].append(float(lh[1]))

#print(s)

#sn={}
for g, z in s.items():
    v1=z[0]/z[2]
    v2=z[1]/z[2]
    sm=v1+v2
    #sn[g]=round(v1*10**6/sm, 2), round(v2*10**6/sm, 2)


    if z[0]/z[1]>=2:
       print("Экспрессия гена ", g, " выше в образце 1\n", "TPM1=", round(v1*10**6/sm, 2), "TPM2=", round(v2*10**6/sm, 2))

    if z[1]/z[0]>=2:
        print("Экспрессия гена ", g, " выше в образце 2\n", "TPM1=", round(v1 * 10 ** 6 / sm, 2), "TPM2=", round(v2 * 10 ** 6 / sm, 2))


#print(sn)
