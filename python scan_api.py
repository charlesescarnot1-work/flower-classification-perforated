import sys
import importlib

print(f"--- SCAN API PERFORATED (Python {sys.version.split()[0]}) ---")

# Liste des fichiers qu'on a vus dans le dossier
modules_to_test = [
    "globals_perforatedai",
    "library_perforatedai",  # <-- Je parie sur celui-là
    "modules_perforatedai",
    "network_perforatedai",
    "tracker_perforatedai",
    "utils_perforatedai"
]

found_function = False

for mod_name in modules_to_test:
    full_name = f"perforatedai.{mod_name}"
    print(f"\n>> Tentative d'ouverture de : {mod_name}...")
    
    try:
        # Import dynamique
        module = importlib.import_module(full_name)
        print(f"   [SUCCÈS] Module chargé !")
        
        # On liste tout ce qui ne commence pas par '__'
        attrs = [a for a in dir(module) if not a.startswith("__")]
        
        if not attrs:
            print("   (Vide ou caché)")
        else:
            for a in attrs:
                print(f"   -> TROUVÉ : {a}")
                # On cherche des mots clés intéressants
                if "init" in a.lower() or "optim" in a.lower() or "model" in a.lower() or "pb" in a.lower():
                    print(f"      *** BINGO POTENTIEL ***")
                    found_function = True

    except ImportError as e:
        print(f"   [ÉCHEC] {e}")
    except Exception as e:
        print(f"   [ERREUR] {e}")

print("\n------------------------------------------------")