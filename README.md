# Intelligence Research and Fundamentals

[![Python 3.13+](https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/uv-Environment-DE5FE9?logo=uv&logoColor=white)](https://docs.astral.sh/uv/)
[![JupyterLab](https://img.shields.io/badge/JupyterLab-Notebooks-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)

Applied research in artificial intelligence and machine learning, grounded in the mathematics and algorithms behind practical engineering decisions.

Each investigation starts with a specific problem. How much observation history does a control policy need? When does compressing a document index compromise retrieval quality? Which errors make an automated workflow more expensive than manual review? The aim is to identify the assumptions that drive model behavior and measure what changes when those assumptions no longer hold.

[Research scope](#research-scope) · [Study structure](#study-structure) · [Experiment design](#experiment-design) · [Topic index](#topic-index) · [Environment](#environment)

## Research scope

The following questions illustrate the planned research across seven domains.

| Domain | Application | Research question |
| --- | --- | --- |
| Mathematics | Document retrieval | How much memory can a low-rank approximation save before recall at 10 falls below an acceptable threshold? |
| Classical AI | Warehouse routing | How does the choice of search heuristic affect route length and planning time when aisles close? |
| Machine learning | Inventory replenishment | How does delayed feedback affect a reinforcement learning policy when supplier lead times vary? |
| Deep learning | Document layout analysis | Does a larger receptive field improve table detection on pages with multiple columns? |
| Natural language processing | Support ticket routing | At what confidence threshold should a classifier defer to a human when misrouting costs vary by queue? |
| Computer vision | Scanned document processing | When does correcting page skew improve OCR accuracy enough to justify the additional processing time? |
| Time series | Inference capacity planning | How often does a demand forecast underestimate peak traffic over the time needed to provision new capacity? |

## Study structure

Each topic groups independent studies by application. For example, [inference latency under load](machine_learning/regression/inference_latency/) uses synthetic measurements to isolate how a high-leverage observation affects a regression forecast.

Each study lives at `<domain>/<topic>/<study>/`.

| Path | Purpose |
| --- | --- |
| `README.md` | Research question, assumptions, protocol, reproduction steps, and conclusions |
| `code/` | Implementations, baselines, and evaluation scripts |
| `notebooks/` | Exploratory analysis and visualizations |
| `notes/` | Mathematical derivations, references, and design decisions |
| `results/` | Small, versioned metrics tables and figures |

Copy the [study template](templates/study/) into a topic directory to start an investigation. Use the [experiment log](templates/experiment.md) in its `notes/` directory for individual comparisons.

## Experiment design

Each investigation documents the engineering decision, the evidence needed to make it, and the limits of the result.

- **Problem and constraints.** Define the operating conditions, baseline, and cost of an error.
- **Theoretical basis.** Identify the relevant mathematical assumptions and derive a prediction that the experiment can test.
- **Controlled comparison.** Specify what changes, what stays fixed, and which metrics capture both performance and resource use.
- **Findings and limitations.** Report variability, examine failure cases, and state where the evidence supports a recommendation.

## Topic index

| Domain| Topics |
| --- | --- |
| Mathematics | [linear algebra](mathematics/linear_algebra/), [calculus](mathematics/calculus/), [probability](mathematics/probability/), [statistics](mathematics/statistics/), [optimization](mathematics/optimization/) |
| Classical AI | [search algorithms](classical_ai/search_algorithms/), [constraint satisfaction](classical_ai/constraint_satisfaction/), [knowledge representation](classical_ai/knowledge_representation/), [probabilistic reasoning](classical_ai/probabilistic_reasoning/) |
| Machine learning | [regression](machine_learning/regression/), [classification](machine_learning/classification/), [clustering](machine_learning/clustering/), [dimensionality reduction](machine_learning/dimensionality_reduction/), [ensemble methods](machine_learning/ensemble_methods/), [model evaluation](machine_learning/model_evaluation/), [reinforcement learning](machine_learning/reinforcement_learning/) |
| Deep learning | [neural networks](deep_learning/neural_networks/), [backpropagation](deep_learning/backpropagation/), [convolutional networks](deep_learning/convolutional_networks/), [recurrent networks](deep_learning/recurrent_networks/), [transformers](deep_learning/transformers/) |
| NLP | [text preprocessing](nlp/text_preprocessing/), [text representation](nlp/text_representation/), [text classification](nlp/text_classification/), [sequence labeling](nlp/sequence_labeling/), [topic modeling](nlp/topic_modeling/) |
| Computer vision | [image processing](computer_vision/image_processing/), [image classification](computer_vision/image_classification/), [object detection](computer_vision/object_detection/) |
| Time series | [decomposition](time_series/decomposition/), [forecasting](time_series/forecasting/), [anomaly detection](time_series/anomaly_detection/) |

## Environment

The shared environment requires Git, Python 3.13 or later, and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/tsen09/intelligence-research-and-fundamentals.git
cd intelligence-research-and-fundamentals
uv sync
```

Launch JupyterLab from the repository root with `uv run jupyter lab`. The shared dependencies cover numerical analysis, visualization, and classical machine learning.
