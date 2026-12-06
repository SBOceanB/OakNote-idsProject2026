# OakNote — Interactive Estonian Tree & Shrub Identification

**Authors:** Helena Sinilaid and Hanna Liisa Karpelin

## Motivation & Goal
Identifying Estonian trees and shrubs in nature can be challenging—especially outside of summer or when comparing visually similar species (such as different maples, willows, or spruces). While computer vision models can narrow a photo to a few likely candidates, they often struggle to separate look-alike species in poor lighting or at varying angles.

The goal of **OakNote** is to build an interactive, human-in-the-loop identification system that combines:
1. **Computer Vision (team 1):** Predicts the Top-5 most likely species from a user's photo.
2. **Guided Sensory & Morphological Questions (team 2):** Uses a structured 150-species botanical trait matrix to ask targeted follow-up questions (e.g., leaf texture, smell when rubbed, bud arrangement, bark color, or prickly branches). This narrows candidates to a single species while teaching the user which traits to look for.

## Repository Structure
- `Puud_põõsad - Kõik.csv` — The cleaned, standardized, and machine-readable dataset containing 150 Estonian tree and shrub species across 14 morphological and sensory traits.
- `tree_vits_v3_int8.onnx` — Quantized Vision Transformer (ViT) model (392×392 input) created and trained by **Team 1** for 146-species visual classification.
- `tree_vits_v3_336_int8.onnx` — Lightweight quantized Vision Transformer (ViT) model variant (336×336 input) created and trained by **Team 1**.
- `treelist.py` — Synchronized 146-species class mapping list (Estonian common names and Latin scientific names) matching the exact output indices of **Team 1's** ONNX models.
- `Tree_Images/` — Sample test images (`Betula_nana.jpg`, `Cotoneaster_horizontalis.jpg`, `Euonymus_nanus.jpg`, `Kerria_japonica.jpg`, and `test_puu.jpg`) along with `ATTRIBUTIONS.md` documenting CC BY-SA 4.0 image credits.
- `IDS2026_HW07.ipynb` — Homework 7 notebook covering initial project setup, stakeholder and business understanding, and preliminary data understanding.
- `IDS2026_HW10.ipynb` — Homework 10 CRISP-DM analysis notebook covering data preparation, baseline comparison, hybrid trait-filtering logic, and evaluation.
- `OakNote_codes.ipynb` — Full hybrid identification pipeline integrating **Team 1's** ONNX vision models with **Team 2's** dynamic trait elimination, confidence progression experiments.
- `oaknote_accuracy.png` — Evaluation chart showing identification confidence progression across guided follow-up questions.
- `oaknote_pca_similarity.png` — 2D Principal Component Analysis (PCA) map visualizing morphological similarity across all 150 species.
- `oaknote_trait_power.png` — Horizontal bar chart ranking the 12 botanical traits by their splitting power (`nunique`).
- `README.md` — Project overview, file descriptions, and instructions for reproducing the work.

## How to Reproduce / Repeat Our Analysis
1. **Clone the repository** and ensure Python 3.8+ with `pandas` and `jupyter` installed (`pip install pandas jupyter`).
2. **Inspect the dataset:** Load `Puud_põõsad - Kõik.csv` using `pandas.read_csv('Puud_põõsad - Kõik.csv')` to verify the 150 species and 14 standardized trait columns.
3. **Run the notebook:** Open OakNote_codes.ipynb (or IDS2026_HW10.ipynb) in Jupyter Notebook or VS Code and run the cells to test single images or the Tree_Images folder. The pipeline runs inference with Team 1's ONNX model, displays the initial Top-5 predictions, and interactively filters the full species pool using follow-up morphological questions.
4. **Important:** Make sure that you run the first cell first so that all imports, the dataset, and the ONNX model load properly. Also, when testing tree images (e.g., identify_species("test_puu.jpg")), make sure the image file is placed in the "Tree_Images" folder that resides in the same folder as the OakNote_codes.ipynb file.
