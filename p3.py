#(p3.py) Suma wierszy i kolumn Tablica dwuwymiarowa (macierz) zawiera
#taką samą liczbę wierszy i kolumn.
# Zdefiniuj funkcję f(array2D), która dla podanej tablicy zwraca True,
#  gdy suma wartości w każdym wierszu jest równa sumie wartości w odpowiadającej mu kolumnie 
 # (np. suma wiersza 3 równa się sumie kolumny 3), a w przeciwnym razie False.
#f([[3,7,2],
# [4,2,5],
# [5,2,1]]) to True , f([[3,7,2],[4,2,5],[9,2,1]]) to False

def f(array2D):
    row_sum = 0
    for i in range(len(array2D)):
        row_sum += sum(array2D[i])
        col_sum = 0

        for j in range(len(array2D)):
            col_sum += array2D[j][i]

        if row_sum != col_sum:
            return False
    
        return True

        
if __name__=="__main__":
    print( f([[3,7,2],[4,2,5],[5,2,1]]))