a = int(input("Введите число и мы проверим его на четность: "))
def chotnost(a):
    if a%2==0:
        return("Чётное")
    else:
        return("Нечётное")
print (chotnost(a))