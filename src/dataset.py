import torch
import torchvision
import torchvision.transforms as transforms
from torch.utils.data import DataLoader
import scipy

def get_dataloaders(batch_size=32, num_workers=0):
    """
    Télécharge et prépare le dataset Oxford Flowers 102.
    """
    
    # 1. Normalisation (Standards ImageNet)
    mean = [0.485, 0.456, 0.406]
    std = [0.229, 0.224, 0.225]
    
    # 2. Data Augmentation
    train_transform = transforms.Compose([
        transforms.RandomResizedCrop(224),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ToTensor(),
        transforms.Normalize(mean, std)
    ])
    
    # 3. Test Transform
    test_transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean, std)
    ])
    
    print("Chargement des fleurs (Oxford 102)...")
    
    # 4. Téléchargement
    train_ds = torchvision.datasets.Flowers102(root='./data', split='train', 
                                               download=True, transform=train_transform)
    
    test_ds = torchvision.datasets.Flowers102(root='./data', split='val', 
                                              download=True, transform=test_transform)
    
    # 5. Création des chargeurs
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True, 
                              num_workers=num_workers)
    
    test_loader = DataLoader(test_ds, batch_size=batch_size, shuffle=False, 
                             num_workers=num_workers)
    
    return train_loader, test_loader

if __name__ == "__main__":
    train, test = get_dataloaders()
    print(f"--- Succès ! ---")
    print(f"Images d'entraînement : {len(train.dataset)}")
    images, labels = next(iter(train))
    print(f"Taille d'un batch : {images.shape}")