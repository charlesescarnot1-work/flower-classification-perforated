import torch
import torch.nn as nn
from torchvision.models import resnet18, ResNet18_Weights

def get_model(num_classes=102, pretrained=True):
    """
    Construit un modèle ResNet18 adapté pour Oxford Flowers.
    
    Args:
        num_classes: 102 pour Oxford Flowers.
        pretrained: Si True, utilise un cerveau qui a déjà appris sur ImageNet.
    """
    
    print(f"Création du modèle ResNet18 (Pretrained={pretrained})...")
    
    # 1. Charger le cerveau pré-entraîné
    # weights=DEFAULT télécharge les meilleurs poids disponibles
    weights = ResNet18_Weights.DEFAULT if pretrained else None
    model = resnet18(weights=weights)
    
    # 2. Le "Freezing" (Congélation) - OPTIONNEL MAIS RECOMMANDÉ
    # On dit au modèle : "Garde tes connaissances de base (formes, couleurs, textures)".
    # On ne veut entraîner que la dernière couche pour aller vite.
    # (On pourra décongeler plus tard pour affiner si besoin).
    for param in model.parameters():
        param.requires_grad = False
    
    # 3. La Chirurgie (Remplacement de la tête)
    # ResNet18 finit par une couche 'fc' (Fully Connected) de 1000 sorties.
    # On la remplace par une couche de 102 sorties.
    # Note : Cette nouvelle couche est vide, elle va devoir tout apprendre.
    input_features = model.fc.in_features # C'est 512 pour ResNet18
    model.fc = nn.Linear(input_features, num_classes)
    
    # Note importante pour l'entretien :
    # La nouvelle couche model.fc a automatiquement requires_grad=True.
    # Donc seul ce bout du cerveau va apprendre. C'est très efficace.
    
    return model

# --- Bloc de test ---
if __name__ == "__main__":
    # On vérifie que la chirurgie a réussi
    model = get_model(num_classes=102)
    
    # On crée une fausse image (1 image, 3 couleurs, 224x224)
    fake_image = torch.randn(1, 3, 224, 224)
    
    # On demande au modèle ce qu'il en pense
    output = model(fake_image)
    
    print(f"--- Succès ! ---")
    print(f"Sortie du modèle : {output.shape}") 
    # Doit afficher [1, 102] -> 1 image, 102 probabilités (une par fleur)