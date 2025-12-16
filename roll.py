#!/usr/bin/env python3
import random

class P:
    def __init__(self, name: str):
        self.name = name
        self.d = 0
        self.h = 0
        self.b = 0
        self.f = 0
        self.i = 0

if __name__ == "__main__":
    roll = 0

    players = []

    p1 = P("Caesar")
    p2 = P("Caligula")
    p3 = P("Augustus")
    p4 = P("Nero")

    players.append(p1)
    players.append(p2)
    players.append(p3)
    players.append(p4)

    total_rolls = [10, 50, 100, 200]
    
    for t in total_rolls:
        for i in range (1, t):

            roll = random.randint(2, 12)
            match(roll):
                case 2:
                    p3.d += 3
                    p4.d += 3

                case 3:
                    p1.d += 1
                    p2.d += 1
                    p3.d += 1
                    p4.d += 1

                case 4:
                    p1.f += 1
                    p1.b += 1
                    p2.i += 1
                    p2.h += 1
                    p3.h += 1
                    p3.f += 1
                    p4.b += 1
                    p4.h += 1

                case 5:
                    p1.h += 1
                    p2.i += 1
                    p3.f += 1
                    p4.b += 1

                case 6:
                    p1.b += 1
                    p2.h += 1
                    p3.i += 1
                    p4.f += 1

                case 7:
                    pass

                case 8:
                    p1.f += 1
                    p2.b += 1
                    p3.h += 1
                    p4.i += 1

                case 9:
                    p1.i += 1
                    p2.f += 1
                    p3.b += 1
                    p4.h += 1

                case 10:
                    p1.h += 1
                    p1.i += 1
                    p2.f += 1
                    p2.b += 1
                    p3.b += 1
                    p3.i += 1
                    p4.i += 1
                    p4.f += 1

                case 11:
                    p1.d += 1
                    p2.d += 1
                    p3.d += 1
                    p4.d += 1

                case 12:
                    p1.d += 3
                    p2.d += 3

                case default: 
                    print("ERROR: KYS")

        print("#####################################")
        print(f"Total Rolls: {t}")
        for p in players:
            print(f"{p.name}\nDinari: {p.d}\nHorses: {p.h}\nBrick: {p.b}\nFood: {p.f}\nIron: {p.i}")
            print()




