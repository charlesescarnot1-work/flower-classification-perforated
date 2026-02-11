import perforatedai
import inspect

print("\n--- INSPECTION APPROFONDIE ---")

# 1. Où est installée la librairie ?
if hasattr(perforatedai, '__file__'):
    print(f"Emplacement : {perforatedai.__file__}")

# 2. Qu'est-ce qu'il y a dedans ? (Fonctions, Classes)
print("\n[LISTE DES FONCTIONS DISPONIBLES]")
contenu = dir(perforatedai)
found_something = False

for item in contenu:
    # On ignore les trucs techniques qui commencent par __
    if not item.startswith("__"): 
        print(f"  -> {item}")
        found_something = True

if not found_something:
    print("  (Aucune fonction visible directement à la racine)")

print("\n----------------------------------")