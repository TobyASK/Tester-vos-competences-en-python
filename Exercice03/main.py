words = ["python", "programmation", "langage", "ordinateur", "apprentissage"]


# Fonction pour compter les voyelles
def count_vowels(word):
    vowels = "aeiouAEIOU"
    return sum(1 for char in word if char in vowels)


# Liste de compréhension avec tuples (mot, nombre de voyelles)
word_vowel_list = [(word, count_vowels(word)) for word in words]

# Affichage de la liste
print(word_vowel_list)
