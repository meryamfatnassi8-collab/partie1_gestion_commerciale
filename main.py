from gestion_commerciale.marge import calculer_marge
from gestion_commerciale.tva import calculer_tva
from gestion_commerciale.interets import calculer_interets_simples
from gestion_commerciale.ventes import calculer_total_ventes


def lire_nombre(message):
    while True:
        try:
            valeur = float(input(message).replace(",", "."))
            if valeur < 0:
                print("Veuillez saisir une valeur positive ou nulle.")
                continue
            return valeur
        except ValueError:
            print("Entrée invalide. Saisissez un nombre.")


def menu():
    while True:
        print("\n=== BOITE A OUTILS DE GESTION COMMERCIALE ===")
        print("1. Calcul de la marge commerciale")
        print("2. Calcul de la TVA")
        print("3. Calcul des intérêts simples")
        print("4. Calcul du total des ventes")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            cout = lire_nombre("Coût d'achat : ")
            vente = lire_nombre("Prix de vente : ")
            print(f"Marge commerciale : {calculer_marge(vente, cout):.2f}")
        elif choix == "2":
            montant = lire_nombre("Montant HT : ")
            taux = lire_nombre("Taux de TVA (%) : ")
            ht, tva, ttc = calculer_tva(montant, taux)
            print(f"Montant HT : {ht:.2f} | TVA : {tva:.2f} | TTC : {ttc:.2f}")
        elif choix == "3":
            capital = lire_nombre("Capital : ")
            taux = lire_nombre("Taux annuel (%) : ")
            duree = lire_nombre("Durée (années) : ")
            print(f"Intérêts simples : {calculer_interets_simples(capital, taux, duree):.2f}")
        elif choix == "4":
            quantite = lire_nombre("Nombre d'articles vendus : ")
            prix = lire_nombre("Prix unitaire : ")
            print(f"Total des ventes : {calculer_total_ventes(quantite, prix):.2f}")
        elif choix == "0":
            print("Fin du programme.")
            break
        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    menu()
