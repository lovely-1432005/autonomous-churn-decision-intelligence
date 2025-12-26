# Autonomous Churn Decision Intelligence System

## Overview
An end-to-end AI/ML system that predicts customer churn, explains model decisions, 
recommends business actions, and monitors data drift.

## Key Features
- Churn prediction using Gradient Boosting
- Explainable AI with SHAP
- Action recommendation layer
- Statistical data drift detection (PSI)
- FastAPI-based inference service

## Tech Stack
Python, Scikit-learn, XGBoost, SHAP, MLflow, FastAPI

## Architecture
Training and validation are performed in a notebook environment.
Inference services are designed for deployment in external environments.

## How to Run
1. Install dependencies  
   `pip install -r requirements.txt`

2. Train model  
   Run notebook in `notebooks/`

3. Start API (local)  
   `uvicorn api.app:app --reload`