#(p2.py) Unikalna liczba Tablica (lista) zawiera co najmniej 3 liczby całkowite.
 #Wszystkie liczby w tablicy są takie same z wyjątkiem jednej.
#  Zdefiniuj funkcję f(arr), która zwraca tę liczbę z tablicy arr, która różni się od pozostałych.
  # Przykład: f([7,7,7,7,7,5,7,7]) -> 5

def f(arr):
   for number in arr:
       
       if arr.count(number) == 1:
           return number


    
        
if __name__=="__main__":
    print( f([7,7,7,7,7,5,7,7]))