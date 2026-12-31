def calculer_marge(prix_vente, cout_achat):
    """Retourne la marge commerciale : prix de vente - coût d'achat."""
    if prix_vente < 0 or cout_achat < 0:
        raise ValueError("Les montants doivent être positifs ou nuls.")
    return prix_vente - cout_achat
