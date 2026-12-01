a = int(input("Введите число и мы проверим простое ли оно: "))
def prostota (a):
    if a <= 1:
        return("Число непростое")
    for i in range(2,a):
        a%i==0
        if a%i==0:
            return ("Число непростое")
    return ("Число простое")
print(prostota(a))