# DecodeLabs AI Engineering Industrial Training Portfolio (Batch: 2026)

Welcome to my Artificial Intelligence Engineering portfolio completed during my remote industrial training at DecodeLabs. This repository contains three foundational AI architecture milestones, transitioning from strict deterministic control flow to probabilistic data classification and personalized predictive logic.

---

## 🛠️ Project 1: The Rule-Based AI Chatbot

### Architecture Overview
Project 1 builds the deterministic control layer ("White Box" architecture) of an intelligent interface. Before managing probabilistic models, this system implements hard-coded rules ensuring 100% predictability, complete traceability, and zero hallucination risk. 

It implements a continuous Input-Process-Output (IPO) loop utilizing:
* **Sanitization & Normalization:** Converts raw user input via string manipulation to eliminate casing and spacing discrepancies.
* **Deterministic Logic:** Runs an infinite execution loop until explicitly broken by a user exit command.

---

## 📊 Project 2: Data Classification Using AI

### Architecture Overview
Project 2 marks the predictive phase, shifting from manual heuristics to **Supervised Learning**. Instead of hard-coding rules, historical training data is provided to allow the machine to mathematically derive its own decision boundaries.

The pipeline utilizes:
* **Dataset:** The Iris Benchmark (150 balanced samples, 4 dimensions, 3 target classes).
* **Data Scaling:** Normalizes features to a mean of 0 and variance of 1 to prevent numerical magnitude bias.
* **Model:** A K-Nearest Neighbors (KNN Classifier) trained on an 80/20 train-test split.
* **Validation Layer:** A Confusion Matrix and Macro F1-Score to evaluate true class alignment and bypass accuracy illusions.

---

## 🎯 Project 3: AI Recommendation Logic

### Architecture Overview
Project 3 focuses on content-based filtering logic to eliminate choice overload. This engine moves past passive classification into active prediction, serving as a digital matchmaker between incoming user profile states and discrete item vectors.

The solution resolves standard data friction points by:
* **Vocabulary Space Alignment:** Mapping descriptive features into a unified dimensional array to avoid text matching discrepancies.
* **Cosine Similarity Mathematics:** Calculating the angular alignment between user interest arrays and item arrays, ignoring vector magnitude to evaluate preference direction precisely.
* **Cold Start Bypassing:** Utilizing an onboarding interview process to bootstrap baseline preference metrics instantly without requiring historical group data.

---
**Verification Standard:** All projects architectural baselines verified under DecodeLabs structural frameworks.