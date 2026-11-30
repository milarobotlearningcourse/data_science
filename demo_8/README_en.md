# Demo 8: time series, forecasting Québec’s electricity demand

[Version française](README.md)

This demo forecasts **Québec’s electricity demand**, hour by hour, with the tools of lecture 22 on time series: past values are the features, a linear autoregressive model learns to predict the next one, and we look at what happens when the data changes with the seasons. It ends with a comparison against **Timestral**, a time series foundation model released by Mistral in October 2026, used without any training.

**The notebook is available in French for now. The English version will follow.**

## Notebook

| Notebook | Français | Colab | English |
|---|---|---|---|
| **01 — Time series** | [Open](notebooks/fr/01_series_temporelles.ipynb) | [Open in Colab](https://colab.research.google.com/github/milarobotlearningcourse/data_science/blob/main/demo_8/notebooks/fr/01_series_temporelles.ipynb) | Coming soon |

| Section | Content | Suggested time |
|---|---|---|
| The data | Hourly demand from 2019 to 2023, and what repeats in it | 2 min |
| A. Splitting by time | Shuffled or chronological split, `TimeSeriesSplit` | 5 min |
| B. Autoregression is a regression | Baselines, the lag table, a linear model, choosing q, forecasting 48 hours | 10 min |
| C. When the distribution moves | A non-stationary series, a frozen or retrained model, a hidden variable | 6 min |
| D. A foundation model, without training | Timestral-5M, prediction intervals, final comparison | 5 min |
| Takeaways | Summary and link to deployment | 2 min |

The notebook has two **À vous** exercises: writing the “same hour last week” baseline, with a reference answer to open after trying, then choosing the model’s number of lags.

## Setup and data

The notebook runs on macOS, Linux and Windows, without a graphics card, and takes less than a minute to run. **Google Colab is the easiest option:** pandas and scikit-learn are already installed, and section D installs Timestral itself. Otherwise, use the shared environment described in the [repository README](../README_en.md), with this demo’s dependency group:

```sh
git pull --ff-only
uv sync --group timeseries
```

Sections A to C need only pandas and scikit-learn: `uv sync` is enough. The `timeseries` group adds PyTorch and [Timestral](https://github.com/mistralai/timestral) (version 1.0.0, installed from GitHub) for section D. On Linux, PyTorch also downloads the CUDA libraries (about 5 GB), even without an NVIDIA card: prefer Colab if your connection or disk space is limited. Section D downloads the [Timestral-5M](https://huggingface.co/mistralai/Timestral-5M) weights (21 MB) from Hugging Face.

The data is in the file [`demande_electricite_quebec_2019_2023.csv`](demande_electricite_quebec_2019_2023.csv): the average demand of each hour, in megawatts, from 2019 to 2023. It comes from Hydro-Québec’s [History of electricity demand in Québec](https://www.hydroquebec.com/documents-data/open-data/history-electricity-demand-quebec/), published under the [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) licence. The script [`preparer_donnees.py`](preparer_donnees.py) joins the five yearly files and puts them on a regular hourly grid: it averages the duplicated hour when clocks go back, fills the 50 hours without a value by interpolation and fixes one mistyped date.

<sub>Prepared by Jaydan Aladro</sub>
