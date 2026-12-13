
with open("1/mhc.fa", "r") as file:
    #r-read - чтение файла, сообщить тип взаимодействия с файлом
    content = file.read()
    lines=content.splitlines()
    #lines - это список строк
    n=0
    s = {}
    while n<len(lines): #пока n меньше размера нашего списка

        g=lines[n+1]+lines[n+2]+lines[n+3]+lines[n+4]
        #сравнение с имеющимися гаплотипами
        if g in s:
            names = s[g]
            names.append(lines[n])
        else:
            s[g]=[lines[n]]
        n=n+5

#весь предыдущий код распределяет манулов по группам (ключам в словаре)

sn={}
for g, names in s.items(): # items возвращает список из кортежей, которые создаёт. В нашем случае каждый кортеж это (гаплотип, список из имён)
    sn[g]=len(names)

pl=list(sn.items())

#import  random
#random.shuffle(pl)
#надо чтобы удостовериться что всё работает

for j in range(0, len(pl)):
    for i in range(0, len(pl)-1):
        a=pl[i]
        b=pl[i+1]
        if a[0]>b[0]:
            pl[i]=b
            pl[i+1]=a

for j in range(0, len(pl)):
    for i in range(0, len(pl)-1):
        a=pl[i]
        b=pl[i+1]
        if a[1]<b[1]:
            pl[i]=b
            pl[i+1]=a

for g, c in pl:
    print(g,"\n", c, "\n")