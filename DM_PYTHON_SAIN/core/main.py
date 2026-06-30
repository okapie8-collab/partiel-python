n = 4

def fibonacci(n: int) -> int:
    """Cette fonction retourne la n-ième itération de la suite de Fibonacci
    :param: n est le dernier élément de la suite
    :return: le resultat de la suite de Fibonacci
    """

    preced1 = 0
    preced2 = 1

    for i in range(2,n+1):
        suivant = preced1 + preced2
        preced1 = preced2
        preced2 = suivant
    final = suivant  
    return final

ko = fibonacci(n)
print(ko)