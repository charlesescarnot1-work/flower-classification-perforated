import matplotlib.pyplot as plt
import os

def plot_comparison():
    results = {}
    
    # Lecture du fichier results.txt
    if not os.path.exists("results.txt"):
        print("Erreur : Lancez d'abord les entraînements !")
        return

    with open("results.txt", "r") as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) >= 2:
                name = parts[0]
                acc = float(parts[1])
                # On garde le dernier résultat pour chaque mode
                results[name] = acc

    if not results:
        print("Aucune donnée trouvée.")
        return

    # Préparation du graphique
    names = list(results.keys())
    values = list(results.values())
    
    # Nettoyage des noms pour l'affichage
    display_names = [n.replace('_', ' ').title() for n in names]
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(display_names, values, color=['#bdc3c7', '#3498db'])
    
    plt.ylabel('Validation Accuracy (%)')
    plt.title('Comparison: Standard ResNet vs Perforated AI (Simulated)')
    plt.ylim(0, 100)
    
    # Ajout des valeurs sur les barres
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1, f"{yval:.2f}%", ha='center', va='bottom', fontweight='bold')
    
    plt.savefig("comparison_chart.png")
    print("Graphique sauvegardé sous 'comparison_chart.png'")
    plt.show()

if __name__ == "__main__":
    plot_comparison()