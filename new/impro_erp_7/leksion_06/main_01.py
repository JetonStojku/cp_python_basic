"""U1"""
"""
Ndertoni nje funksion i cili merr nga perdoruesi nje liste
me tuple me 2 numra (qe simbolizon produktet e shitura ne nje fature)
te cilat perfaqesojne vlera e pare e tuple
cminim e produktit dhe vlera e dyte sasine e shitur.
Funksioni duhet te printoj totalin per cdo produkt dhe
grand total te fatures.

shembull:
fatura = [(200, 1), (300, 4), (100, 7), (50, 6), (20, 8), (1000, 1)]
pergjigja:
                200
                1200
                700
                300
                160
                1000
grand total:    3560

"""


def print_invoice(products):
    total = 0
    for price, qty in products:
        total += price * qty
        print(f"\t\t\t\t{price * qty}")
    print(f"Grand total:\t{total}")


invoice = [(200, 1), (300, 4), (100, 7), (50, 6), (20, 8), (1000, 1)]
print_invoice(invoice)
