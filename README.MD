# Pipeline for Causal Relationship Extraction Using Large Language Models

## Overview

This project implements an end-to-end pipeline for extracting causal relationships from unstructured text using Large Language Models (LLMs).

The system processes text documents, identifies causal statements, extracts causal triplets in the form:

(cause, relation, effect)

and represents the extracted knowledge as a directed causal graph.

---

## Features

* Text extraction from TXT, PDF, and DOCX files
* Text preprocessing and sentence segmentation
* LLM-based causal relationship extraction
* Triplet postprocessing and normalization
* Directed graph construction
* Evaluation using Precision, Recall, and F1-score

---

## Project Structure

```text
project/
│
├── data/
│   ├── raw/
│   │   └── sample.txt
│   │
│   └── processed/
│       └── gold.json
│
├── src/
│   ├── text_extractor.py
│   ├── preprocess.py
│   ├── llm_extractor.py
│   ├── postprocess.py
│   ├── graph_builder.py
│   ├── visualize.py
│   └── evaluate.py
│
├── main.py
└── README.md
```

---

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

For evaluation, install the spaCy English model:

```bash
python -m spacy download en_core_web_md
```

---

## Usage

Place the input document inside:

```text
data/raw/
```

Then run:

```bash
python main.py
```

---

## Evaluation

The extracted triplets are compared with manually annotated gold-standard triplets stored in:

```text
data/processed/gold.json
```

The following metrics are reported:

* Precision
* Recall
* F1-score

---

## Example Output

```text
Found 100 candidate sentences

Nodes: 45
Edges: 32

=== EVALUATION ===
Precision: 0.84
Recall: 0.79
F1: 0.81
```

---

## Thesis Context

This project was developed as part of a Bachelor Thesis:

**"Pipeline for Causal Relationship Extraction from Text Using Large Language Models"**

The objective is to investigate how modern LLMs can extract causal knowledge from unstructured documents and transform it into structured representations suitable for analysis and visualization.
