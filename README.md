# PS10 — Image processing (edge detection)

Build two helpers — `load_image` and `edge_detection` — then run a small edge-detection pipeline on a color photo of your choice.

**Due (Medicine):** 24/12/2026 at 08:00 (Asia/Jerusalem).

<a href="https://colab.research.google.com/github/BIU-python-medicine-2027/ps10/blob/main/ps10.ipynb" target="_blank" rel="noopener noreferrer"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a> **Open the notebook in Colab** (Ctrl+click / ⌘+click)

Hebrew walkthrough (optional): `ps10_hebrew_instructions.pdf`.

## Objective

Practice the lecture pipeline: load an RGB image → optional median denoise → Sobel-style edge magnitude → threshold to a binary mask.

## Instructions

Follow the steps in `ps10.ipynb`. You should:

1. Implement `load_image(path)` and `edge_detection(image)` in `image_utils.py`.
2. In `main.py` (and/or the notebook), load **your** color image, denoise with a median filter, run edge detection, threshold, and save a binary PNG.
3. Upload to the repo:
   - `image_utils.py` (required for the autograder)
   - your original color image
   - the binary edge PNG you produced
   - `main.py` with the pipeline you used

## How to submit

1. Accept the Classroom assignment (creates your private GitHub repo).
2. Work in Colab or locally; push `image_utils.py`, `main.py`, and your images.
3. Create a **Release** on GitHub when you are done (same submission style as previous graded problem sets).

## Autograder

The autograder imports your `load_image` / `edge_detection`, runs them on a hidden test image after a median filter, thresholds at `50`, and checks agreement with a reference mask (**score > 0.9**).
