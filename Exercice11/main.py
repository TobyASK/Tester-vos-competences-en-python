class BankAccount:
    def __init__(self, account_holder, balance=0.0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Dépôt de {amount}€ effectué.")
        else:
            print("Le montant du dépôt doit être positif.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Retrait de {amount}€ effectué.")
            else:
                print("Solde insuffisant pour effectuer ce retrait.")
        else:
            print("Le montant du retrait doit être positif.")

    def display_balance(self):
        print(f"Compte de {self.account_holder} : {self.balance}€")


# Exemple d'utilisation
if __name__ == "__main__":
    # Créer un compte
    compte = BankAccount("Jean Dupont", 1000.0)
    # Afficher le solde initial
    compte.display_balance()
    # Effectuer quelques opérations
    compte.deposit(500)
    compte.display_balance()
    compte.withdraw(200)
    compte.display_balance()
    # Tenter un retrait supérieur au solde
    compte.withdraw(2000)
    compte.display_balance()
