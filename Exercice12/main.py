class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


class Library:
    def __init__(self):
        self.books = []
        self.borrowed_books = []

    def add_book(self, book):
        """Ajoute un livre à la bibliothèque."""
        self.books.append(book)

    def remove_book(self, book_title):
        """Supprime un livre de la bibliothèque en utilisant le titre."""
        for book in self.books:
            if book.title == book_title:
                self.books.remove(book)
                return
        print(f"Le livre '{book_title}' n'a pas été trouvé.")

    def borrow_book(self, book_title):
        """Emprunte un livre de la bibliothèque."""
        for book in self.books:
            if book.title == book_title:
                self.books.remove(book)
                self.borrowed_books.append(book)
                return
        print(f"Le livre '{book_title}' n'est pas disponible.")

    def return_book(self, book_title):
        """Rend un livre emprunté à la bibliothèque."""
        for book in self.borrowed_books:
            if book.title == book_title:
                self.borrowed_books.remove(book)
                self.books.append(book)
                return
        print(f"Le livre '{book_title}' n'a pas été emprunté.")

    def available_books(self):
        """Renvoie une liste des titres des livres disponibles."""
        return [book.title for book in self.books]

    def borrowed_books(self):
        """Renvoie une liste des titres des livres empruntés."""
        return [book.title for book in self.borrowed_books]


# Exemple d'utilisation
if __name__ == "__main__":
    # Créer une bibliothèque
    library = Library()

    # Créer quelques livres
    book1 = Book("1984", "George Orwell", 1949)
    book2 = Book("Le Petit Prince", "Antoine de Saint-Exupéry", 1943)
    book3 = Book("Harry Potter", "J.K. Rowling", 1997)

    # Ajouter les livres à la bibliothèque
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    # Afficher les livres disponibles
    print("Livres disponibles:", library.available_books())

    # Emprunter un livre
    library.borrow_book("1984")
    print("Après emprunt de '1984':")
    print("Livres disponibles:", library.available_books())
    print("Livres empruntés:", library.borrowed_books())

    # Rendre le livre
    library.return_book("1984")
    print("Après retour de '1984':")
    print("Livres disponibles:", library.available_books())
    print("Livres empruntés:", library.borrowed_books())
