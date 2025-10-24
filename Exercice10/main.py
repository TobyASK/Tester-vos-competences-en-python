class Person:
    def __init__(self, name, age):
        """
        Initialise une personne avec son nom et son âge.
        Args:
            name (str): Le nom de la personne.
            age (int): L'âge de la personne.
        """
        self.name = name
        self.age = age

    def display_details(self):
        """Affiche les détails de la personne."""
        print(f"Nom: {self.name}, Âge: {self.age}")


class Employee(Person):
    def __init__(self, name, age, salary):
        """
        Initialise un employé avec son nom, son âge et son salaire.
        Args:
            name (str): Le nom de l'employé.
            age (int): L'âge de l'employé.
            salary (float): Le salaire de l'employé.
        """
        super().__init__(name, age)
        self.salary = salary

    def display_details(self):
        """Affiche les détails de l'employé, y compris son salaire."""
        super().display_details()
        print(f"Salaire: {self.salary}")


# Exemple d'utilisation
if __name__ == "__main__":
    # Créer une personne
    person = Person("Alice", 30)
    person.display_details()
    print()  # Ligne vide pour séparer les sorties
    # Créer un employé
    employee = Employee("Bob", 25, 45000)
    employee.display_details()
