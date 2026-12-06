# Deep Learning Practice

PyTorch Use Kore Deep Learning Practice
## Tech Stack

- Python 3.12
- PyTorch (CPU), torchvision, torchmetrics
- NumPy, Pandas, Matplotlib, Seaborn, scikit-learn
- JupyterLab, TensorBoard
- uv (package o environment management), pytest, ruff

## Setup

```bash
git clone https://github.com/mehedi-hassan-dev/deep-learning-practice.git
cd deep-learning-practice
uv sync
uv run python scripts/check_env.py
uv name: deep-learning
```

## Project Structure

```
├── notebooks/   # Practice Notebook
├── src/dlp/     # Reuseable code (seed, device, paths)
├── scripts/     # Terminal ea run script
├── tests/       # Test
├── data/        # Dataset (git- ea nei)
└── models/      # Save kora model (git- ea nei)
```
