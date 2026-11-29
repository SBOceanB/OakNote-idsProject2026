# OakNote — Interactive Estonian Tree & Shrub Identification

**Authors:** Helena Sinilaid and Hanna Liisa Karpelin

## Motivation & Goal
Identifying Estonian trees and shrubs in nature can be challenging—especially outside of summer or when comparing visually similar species (such as different maples, willows, or spruces). While computer vision models can narrow a photo to a few likely candidates, they often struggle to separate look-alike species in poor lighting or at varying angles.

The goal of **OakNote** is to build an interactive, human-in-the-loop identification system that combines:
1. **Computer Vision (team 1):** Predicts the top-5 most likely species from a user's photo.
2. **Guided Sensory & Morphological Questions (team 2):** Uses a structured 150-species botanical trait matrix to ask targeted follow-up questions (e.g., leaf texture, smell when rubbed, bud arrangement, bark color, or prickly branches). This narrows candidates to a single species while teaching the user which traits to look for.

## Repository Structure
* `Puud_põõsad - Kõik.csv` — The cleaned, standardized, and machine-readable dataset containing 150 Estonian tree and shrub species across 14 morphological and sensory traits.
* `IDS2026_HW7.ipynb` — **Homework 7** notebook covering initial project setup, stakeholder and business understanding, and preliminary data understanding of the image dataset.
* `IDS2026_HW10.ipynb` — **Homework 10** The CRISP-DM analysis notebook covering data preparation, baseline comparison, hybrid decision-tree modeling logic, and evaluation.
* `README.md` — Project overview, file descriptions, and instructions for reproducing the work.

## How to Reproduce / Repeat Our Analysis
1. **Clone the repository** and ensure Python 3.8+ with `pandas` and `jupyter` installed (`pip install pandas jupyter`).
2. **Inspect the dataset:** Load `Puud_põõsad - Kõik.csv` using `pandas.read_csv('Puud_põõsad - Kõik.csv')` to verify the 150 species and 14 standardized trait columns.
3. **Run the notebook:** Open `IDS2026_HW10.ipynb` in Jupyter Notebook or VS Code and run all cells to review the data cleaning steps, candidate-filtering logic, and evaluation against the image-only baseline.
4. *(Upcoming integration)* Once the computer vision model from the first sub-team is connected, pass its top-5 predicted species into the trait-filtering module to simulate interactive user Q&A sessions.
