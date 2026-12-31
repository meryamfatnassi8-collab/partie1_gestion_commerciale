def calculer_interets_simples(capital, taux_annuel, duree_annees):
    """Calcule les intérêts simples : capital × taux × durée / 100."""
    if capital < 0 or taux_annuel < 0 or duree_annees < 0:
        raise ValueError("Les valeurs doivent être positives ou nulles.")
    return capital * taux_annuel * duree_annees / 100
