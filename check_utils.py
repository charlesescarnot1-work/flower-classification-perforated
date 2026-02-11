import sys
# On force l'import du sous-module spécifique
try:
    import perforatedai.utils_perforatedai as utils
    print("\n--- VICTOIRE ! MODULE CHARGÉ ---")
    print("Voici ce qu'il y a dans 'utils_perforatedai' :")
    
    functions = dir(utils)
    found = False
    for f in functions:
        if not f.startswith("__"): # On cache les trucs techniques
            print(f"  -> {f}")
            found = True
            
    if not found:
        print("  (Vide ? C'est étrange...)")
        
except ImportError as e:
    print(f"\n--- ÉCHEC ---")
    print(f"Erreur : {e}")
    print("Le fichier existe mais refuse de se charger (problème de DLL Windows ?).")