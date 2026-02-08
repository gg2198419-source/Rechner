from itertools import repeat
import time
while True:
    print("\033[94m" + "Neue Rechnung" + "\033[0m")
    x = input("Schhreibe die erste Zahl ")
    if x == "stop":
        print("Danke, das du unseren Taschenrechner genutzt hast!")
        exit()
    z = input("Nun das Rechenzeichen ")
    y = input("Schreibe die Letzte Zahl ")
    x = float(x)
    y = float(y)

    if z == "+":
        ergebnis = x + y
    elif z == "-":
        ergebnis = x - y
    elif z == "*":
        ergebnis = x * y
    elif z == "/":
        ergebnis = x / y
    else:
        print("Gib gültige Ziffern ein")
        exit()

    ergebis = str(ergebnis)
    round (ergebnis, 2)
    ergebnis = round (ergebnis, 2)
    print("Das ergbnis von der ihrer Rechung " +str(x)+ "" + z + "" + str(y) +  " entspricht " + str(ergebnis) )
    #if ergebis == "0":
        #print("Hättest du selber wissen können")
    print("Danke, das du unseren Taschenrechner nutzt!")
    time.sleep(1)
