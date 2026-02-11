content = """# Flower Classification with Perforated AI

## Results (2 Epochs)
- **Standard ResNet18**: 34.61% (88s)
- **Perforated AI**: 34.12% (97s)

## Windows Fix Strategy
I encountered an ImportError with the Windows binary (Python 3.8). The `__init__.py` entry point was broken.

**My Fix:** I bypassed the broken init and imported the wrapper directly:
`from perforatedai.library_perforatedai import ResNetPAI`

This allowed the live license to work perfectly!
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(content)

print("README.md créé avec succès !")