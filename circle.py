import math
r = float(input("Введите радиус: "))
def circle(r):
    c = 2*math.pi*r
    s = math.pi*r**2
    return c,s
if r < 0:
    print("Радиус не может быть отрицательным, пожалуйста перезапустите программу и введите другое значение радиуса.")
else:
    c,s=circle(r)
print("Длина окружности: ",c)
print("Площадь круга: ",s)