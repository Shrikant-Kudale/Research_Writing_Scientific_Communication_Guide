# Day 10 - Writing the Methodology Section for Experimental Reproducibility

**Date:** 2025-11-10  |  **Level:** Undergraduate / junior

## Overview

A methods section lets another researcher repeat your work. It documents data, software versions, hyperparameters, hardware, random seeds and the analysis procedure.

## Core Rules and Concepts

1. Describe data sources, sizes, splits and preprocessing precisely.
2. Report software and library versions, hardware and random seeds.
3. Specify evaluation metrics and statistical tests before presenting results.
4. Use past tense for what you did and present tense for how the method works.
5. Share code and configuration files in a public repository or supplementary archive.

## Checklist

- [ ] Dataset sizes and splits are reported
- [ ] All hyperparameters listed
- [ ] Seeds and versions recorded
- [ ] Hardware described
- [ ] Code or config link provided

## Template / Syntax Reference

```text
Experimental setup
  Data: <name, size, train/val/test split, preprocessing>
  Implementation: <language, libraries with versions>
  Hardware: <CPU/GPU, RAM>
  Hyperparameters: <table>
  Evaluation: <metrics, repetitions, statistical test>
  Availability: <repository URL / DOI>
```

## Python Helper: `research_helper.py`

Edit `config` for your experiment, run the script before each major experiment and save the JSON output next to your results. Paste the generated sentence into your Methods section and refine it.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `json`

`json` provides storing configuration and logs in a portable format.

```python
import json
cfg = {"seed": 42, "lr": 0.001}
print(json.dumps(cfg, sort_keys=True))
```

## Practice Exercises

1. List every detail someone would need to repeat your experiment.
2. Create a JSON configuration for one past project.
3. Ask a classmate to follow your methods and note what is unclear.

## Navigation

- Previous: Day 09 - Writing a Compelling Introduction (CARS — Create a Research Space Model)
- Next: Day 11 - Presenting Results Objectively — Tables, Error Bars & Statistical Significance

> Revision note (2025-11-10, pass 1): clarified wording and examples.

> Revision note (2025-11-10, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-10, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-10, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-10, pass 5): improved the structure of the examples.
