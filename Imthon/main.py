# 1 topshiriq
sonlar=[5, 12, 3, 20, 7, 9]
data=(4, 7, 10, 3, 6, 1)
katta=max(sonlar)
kichik=(sonlar)
juft=[]
for i in data:
  if i%2==0:
    juft.append(i)
print("katta=",katta)
print("kichik=",kichik)
print("juft=",juft)
# 3 topshiriq
baholar={"Ali": 75, "Vali": 55, "Hasan": 90, "Olim": 40}
for f in list():
    if baholar<60:
        del baholar
print(baholar)
max("Hasan", "Ali", "Vali")
min("Olim", )
# 4 topshiriq
hss=0
while True:
    b=int(input("Son kiriting: "))
    if b<0: break
    if b%3==0: continue
    hss+=b
print("Yigindi=",hss)
# 5 topshiriq
# 6 topshiriq
def orta(*args):
    return sum(args)/len(args)
print(orta(2,4,6,8))
def talaba(**kwargs):
    for kwargs, kwarg in kwargs.items():
        print(f"{kwargs} {kwarg}")
talaba(ism="Qodiral", yosh=18, kurs=1)
# 7 topshiriq
b=input("Son Kiriting: ")
def bot():
    def ichi(x):
        return 2**0
    return ichi
print(bot)
import random
g=[5, 1, 9, 2, 7]
random.shuffle(g)
print(g)
# 8 topshiriq