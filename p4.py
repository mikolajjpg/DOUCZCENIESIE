#(p4.py) Najlepsza średnia Słownik zawiera nazwy przedmiotów oraz uzyskane z nich oceny (listę ocen).
# Zdefiniuj funkcję f(subjects), która dla podanych przedmiotów zwraca nazwę tego przedmiotu,
#dla którego średnia ocen jest najwyższa.

def f(subjects):
    best_sub = ""
    max_avg = 0

    for sub, grades in subjects.items():

        avg = sum(grades)/ len(grades)

        if avg > max_avg:
            max_avg = avg
            best_sub = sub
    
    return best_sub

if __name__=="__main__":
    print( f({"math":[3,4,4], "geo":[5,4,4,4], "comp":[5,4]}))