def calculer_tva(montant_ht, taux_tva):
    """Retourne (montant HT, montant TVA, montant TTC)."""
    if montant_ht < 0 or taux_tva < 0:
        raise ValueError("Le montant et le taux doivent être positifs ou nuls.")
    montant_tva = montant_ht * taux_tva / 100
    montant_ttc = montant_ht + montant_tva
    return montant_ht, montant_tva, montant_ttc
