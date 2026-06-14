# Support Ticket Routing Classifier

## Project Overview

I built this project as part of my 100 Days, 100 Advanced AI Portfolio plan. The project focuses on nlp and text analytics and is designed as a medium-to-advanced portfolio project that I can explain clearly in interviews.

## Motivation

My motivation for this project was to take a genuinely useful AI idea, study how similar open-source projects approach it, and rebuild the concept in my own structure. I wanted the final result to show practical engineering, not only a notebook or copied example.

## Project Purpose

This project demonstrates a complete workflow for support ticket routing classifier. It includes a runnable starter pipeline, reusable source code, configuration, tests, report outputs, and documentation that explains the project journey.

## What I Built

- A structured Python project with a runnable pipeline.
- A configuration-driven workflow under `configs/`.
- A generated report under `reports/`.
- A smoke test under `tests/`.
- GitHub inspiration tracking in `inspiration_repos.json`.
- A README that documents motivation, purpose, challenge, setup, and future improvements.

## What Makes This Project Different

I used GitHub projects only as inspiration, then created my own implementation and repository structure. The goal is to practice building original portfolio projects that connect data, modeling, reporting, and software engineering.

## Most Challenging Part

The most challenging part is keeping the project realistic without making it too large for a daily build. I focused on a version that is useful, explainable, and ready to extend with stronger models, real datasets, dashboards, APIs, or agent workflows.

## Skills Demonstrated

- Python
- NLP
- classification
- workflow automation
- model reporting

## Inspiration Repositories

These repositories were used for research and inspiration only. No code was copied.

- [skywa1ker15/Support_Ticket_Classification](https://github.com/skywa1ker15/Support_Ticket_Classification) - license: NOASSERTION, stars: 0. Support Ticket Classification (NLP) Automates support ticket categorization and priority tagging (high/medium/low) using Python and NLP (NLTK/spaCy, Scikit-learn). Improves response speed and support workflow efficiency. 📩⚡
- [mohammedsaif786/FUTURE_ML_02](https://github.com/mohammedsaif786/FUTURE_ML_02) - license: NOASSERTION, stars: 0. NLP-based support ticket classification system built using Python and Scikit-learn.
- [trisha2435/ai-customer-support-automation](https://github.com/trisha2435/ai-customer-support-automation) - license: NOASSERTION, stars: 0. LLM-powered support automation | 45K tickets | NLP intent classification, sentiment analysis, auto-resolution scoring | Python & scikit-learn
- [Neekhil-Raj/Customer-Support-Ticket-Classification-Pipeline](https://github.com/Neekhil-Raj/Customer-Support-Ticket-Classification-Pipeline) - license: NOASSERTION, stars: 0. End-to-end ML pipeline for automated customer support ticket classification using Python, Spark, and SQL. Features ETL, NLP preprocessing (spaCy, NLTK), model training (Scikit‑learn, TensorFlow), MLflow experiment tracking, Airflow orchestration, ONNX optimization, RAG‑powered LLM responses, and Dockerized AWS deployment.
- [bogulachaitanya/FUTURE_ML_02](https://github.com/bogulachaitanya/FUTURE_ML_02) - license: NOASSERTION, stars: 0. 🚀Task : Support Ticket Classification as part of my Machine Learning Internship at Future Interns. Developed an NLP-based ticket classification system using Python and Scikit-Learn to automatically categorize customer support requests into Billing, Account, and Technical issues. #MachineLearning #Python #NLP

## Setup Instructions

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline --config configs/default.yaml
```

Run tests:

```bash
python -m pytest -q
```

## Repository Structure

```text
configs/        configuration files
data/sample/    sample or placeholder data
notebooks/      experiments and EDA
reports/        generated reports and metrics
src/            reusable implementation
tests/          smoke tests
```

## Future Improvements

- Connect a real public dataset.
- Add stronger model comparison and validation.
- Add explainability, feature importance, or citation outputs.
- Add a dashboard, API, or agent workflow depending on the project.
- Add deployment notes and model monitoring.
