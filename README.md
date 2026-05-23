# MCMC

Educational materials on **Markov Chain Monte Carlo (MCMC)** methods for Bayesian inference and sampling from complex distributions.

## Contents

| Resource | Description |
|----------|-------------|
| [`notebooks/mcmc_tutorial.ipynb`](notebooks/mcmc_tutorial.ipynb) | Interactive Python walkthrough: building blocks, algorithms, diagnostics, and a full Bayesian example |
| [`docs/MCMC_Companion_Guide.pdf`](docs/MCMC_Companion_Guide.pdf) | Standalone reference (conceptual narrative, not a notebook export) |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name=mcmc
jupyter notebook notebooks/mcmc_tutorial.ipynb
```

## Rebuild the companion PDF

```bash
source .venv/bin/activate
python docs/build_companion_pdf.py
```

## License

MIT
