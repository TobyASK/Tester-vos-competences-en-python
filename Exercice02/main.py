students = {
    'Alice': {
         'Mathematiques': 90,
         'Francais': 80,
         'Histoire': 95
    },
    'Bob': {
         'Mathematiques': 75,
         'Francais': 85,
         'Histoire': 70
    },
    'Charlie': {
         'Mathematiques': 88,
         'Francais': 92,
         'Histoire': 78
     }
}

# Demander le nom de l'étudiant
nom_etudiant = input("Entrez le nom de l'étudiant : ")

# Vérifier si l'étudiant existe
if nom_etudiant in students:
    print(f"Notes de {nom_etudiant} :")
    # Afficher les notes pour chaque matière
    total_notes = 0
    nombre_matieres = 0
    for matiere, note in students[nom_etudiant].items():
        print(f"{matiere} : {note}")
        total_notes += note
        nombre_matieres += 1
    # Calculer et afficher la moyenne
    moyenne = total_notes / nombre_matieres
    print(f"Moyenne de {nom_etudiant} : {moyenne}")
else:
    print(f"L'étudiant {nom_etudiant} n'existe pas dans la liste.")
