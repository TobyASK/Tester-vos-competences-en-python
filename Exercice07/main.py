def square(number):
    """
    Calcule le carré d'un nombre.
    Args:
        number: Le nombre à élever au carré.
    Returns:
        int ou float: Le carré du nombre, ou None.
    """
    if not isinstance(number, (int, float)):
        print("Le paramètre doit être un nombre !")
        return None
    return number ** 2


# Exemples de test
print(square(5))        # 25
print(square(3.5))      # 12.25
print(square("abc"))    # Affiche erreur et retourne None
