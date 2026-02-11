import torch
import torch.nn as nn
import torch.optim as optim
import time
import argparse
import os

# --- 1. CONFIGURATION DE LA LICENCE ---
# Mettez votre VRAIE clé ici (celle reçue par email)
os.environ["PERFORATED_API_KEY"] = "VOTRE_CLE_ICI"

# Imports locaux
try:
    from dataset import get_dataloaders
    from model import get_model
except ImportError:
    import sys
    sys.path.append('src')
    from dataset import get_dataloaders
    from model import get_model

# --- 2. IMPORT CHIRURGICAL DE LA LIBRAIRIE ---
# On utilise le module spécifique trouvé lors du scan
PerforatedWrapper = None
try:
    from perforatedai.library_perforatedai import ResNetPAI
    PerforatedWrapper = ResNetPAI
    print("[SYSTEM] Librairie Perforated AI chargée avec succès (via library_perforatedai).")
except ImportError as e:
    print(f"[SYSTEM] Attention : Impossible de charger Perforated AI ({e}).")

def train(args):
    # Configuration GPU/CPU
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"--- Entraînement sur : {device} ---")

    # Chargement Données
    print("Chargement des données...")
    train_loader, test_loader = get_dataloaders(batch_size=32)
    
    # Chargement Modèle de base (ResNet18 standard)
    print("Initialisation du modèle ResNet18...")
    model = get_model(num_classes=102, pretrained=True)
    
    # --- 3. INTÉGRATION RÉELLE ---
    if args.perforated:
        if PerforatedWrapper is None:
            print("\n[ERREUR] Vous avez demandé le mode Perforated, mais la librairie est absente.")
            return
            
        print("\n" + "="*50)
        print("[CONFIG] ACTIVATION DE PERFORATED AI")
        print("Integration: Wrapping ResNet18 dans ResNetPAI...")
        try:
            # On enveloppe le modèle PyTorch standard dans leur wrapper
            model = PerforatedWrapper(model)
            print(" -> SUCCÈS : Dendrites injectées !")
        except Exception as e:
            print(f" -> ECHEC de l'injection : {e}")
            return
        print("="*50 + "\n")
    else:
        print("\n[CONFIG] Mode Standard (Baseline - Sans Dendrites).")

    # Transfert sur le device (CPU/GPU)
    model = model.to(device)

    # Paramètres d'apprentissage
    criterion = nn.CrossEntropyLoss()
    # On optimise tous les paramètres qui requièrent un gradient
    params_to_update = [p for p in model.parameters() if p.requires_grad]
    optimizer = optim.Adam(params_to_update, lr=0.001)

    print(f"Début de l'entraînement pour {args.epochs} époques...")
    start_time = time.time()
    
    # Boucle d'entraînement
    history = []
    for epoch in range(args.epochs):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
        
        train_acc = 100 * correct / total
        
        # Validation
        model.eval()
        val_correct = 0
        val_total = 0
        with torch.no_grad():
            for images, labels in test_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                _, predicted = torch.max(outputs.data, 1)
                val_total += labels.size(0)
                val_correct += (predicted == labels).sum().item()
        
        val_acc = 100 * val_correct / val_total
        
        print(f"Époque [{epoch+1}/{args.epochs}] "
              f"Loss: {running_loss/len(train_loader):.4f} | "
              f"Train Acc: {train_acc:.2f}% | "
              f"Val Acc: {val_acc:.2f}%")
        
        history.append(val_acc)

    total_time = time.time() - start_time
    final_acc = history[-1] if history else 0.0
    
    print(f"\n--- Terminé en {total_time:.1f} secondes ---")
    print(f"Précision Finale : {final_acc:.2f}%")
    
    # Sauvegarde des résultats
    mode_name = "perforated_real" if args.perforated else "standard_baseline"
    with open("results.txt", "a") as f:
        f.write(f"{mode_name},{final_acc:.2f},{total_time:.1f}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=int, default=5, help="Nombre d'époques")
    parser.add_argument("--perforated", action="store_true", help="Activer Perforated AI")
    args = parser.parse_args()
    
    train(args)