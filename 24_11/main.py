from silnik import start
from ocena import sprawdzenie as fntest


def main():
    l = start()
    
    print("Komputer wylosował kod składający się z 4 cyfr.\n"
        "Wpisuj swoje 4 cyfry oddzielone spacją (np. 1 2 3 4).\n"
        "Podpowiedzi po każdej próbie:\n"
        "  cyfra — poprawna cyfra na właściwym miejscu;\n"
        "  '/' — cyfra występuje w kodzie, ale na innym miejscu;\n"
        "  '-' — brak tej cyfry w kodzie.\n\n")

    print(l)
    while True:
        try:
            uinput = list(map(int, input().split()))
            test = fntest(uinput, l)
            if all(isinstance(x, int) for x in test):
                print("WIN!!!")
                break
            print("> ")

        except Exception as e:
            print(e)


if __name__=="__main__":
    main()
