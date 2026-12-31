def calculer_total_ventes(quantite, prix_unitaire):
    """Calcule le total : quantité × prix unitaire."""
    if quantite < 0 or prix_unitaire < 0:
        raise ValueError("Les valeurs doivent être positives ou nulles.")
    return quantite * prix_unitaire
