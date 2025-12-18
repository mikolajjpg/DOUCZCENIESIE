#(p1.py) Karty Karty do gry mają następujące wartości: As (A), Król (K),
#Dama (Q), Walet (J) i 10 (T) mają wartość 10.
# Pozostałe karty mają wartość zgodną z ich numerem (np. 9 to 9). 
#Zdefiniuj funkcję f(player1,player2), która zwraca True,
 # jeśli pierwszy gracz posiada karty o łącznej wartości równej lub wyższej od drugiego gracza,
#a w przeciwnym razie False.
 #  Przykład: f("AJ972", "AQT72") -> False (bo gracz 1 ma mniej punktów).

def f(player1, player2):
    cards = {'A': 10, 'K' : 10, 'Q' : 10, 'J' : 10, 'T' : 10}

    counter_p1 = 0
    for card in player1:
        if card == 'A' or card == 'K' or card == 'Q' or card == 'J' or card == 'T':
            counter_p1 += cards[card]
        else:
            counter_p1 += int(card)
    

    counter_p2 = 0
    for card2 in player2:
        if card2 == 'A' or card2 == 'K' or card2 == 'Q' or card2 == 'J' or card2 == 'T':
            counter_p2 += cards[card2]
        else:
            counter_p2 += int(card2)

    if counter_p1 >= counter_p2:
        return True
    else:
        return False
            
if __name__=="__main__":
    print( f("AJ972", "AQT72"))