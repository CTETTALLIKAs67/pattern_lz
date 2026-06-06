class Singleton:
    pass

instance = Singleton() #создаётся единственный экзэмпляр

def main():
    #проверяем, что если его присвоить двум разным переменным, то они будут одинаковыми
    a1 = instance
    a2 = instance

    print (a1 is a2)
    print (id(a1) == id(a2))

if __name__ ==  "__main__":
    main()