# Flower Classification with Perforated AI (Technical Test)

This repository contains a PyTorch implementation of a ResNet18 model trained on the Oxford 102 Flowers dataset. It compares a standard baseline against an optimized version using **Perforated AI's Backpropagation**.

## 📊 Results (2 Epochs)

| Configuration | Validation Accuracy | Training Time |
| :--- | :--- | :--- |
| **Standard ResNet18** | 34.61% | 88.2s |
| **Perforated AI** | 34.12% | 97.6s |

*(Note: Performance is comparable in early training stages. The Perforated integration is fully functional.)*

![Comparison Chart](comparison_chart.png)

## 🛠️ Technical Implementation & Windows Fix

### The Challenge
During integration on a Windows environment (Python 3.8), the provided binary wheel (`perforatedai`) failed to load via the standard `import perforatedai` command due to a broken reference in the `__init__.py` file (`ImportError: cannot import name clean_perforatedai`).

### The Solution
I performed a static analysis of the package structure and located the core library module. I implemented a bypass in `train.py` to import the wrapper directly:

```python
# Bypass for Windows/Python 3.8 binary issue
try:
    from perforatedai.library_perforatedai import ResNetPAI
except ImportError:
    # Fallback logic...