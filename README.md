cat > README.md <<'EOF'
# Hallucination in LLM under Adversarial Attack

This repository contains an implementation for studying how adversarial prompts can trigger hallucinated responses in Large Language Models (LLMs). The project focuses on analyzing hallucination behavior under adversarial settings using models such as Vicuna-7B and LLaMA-2-7B-chat.

The goal of this work is to understand how small or unusual changes in input prompts can influence model behavior and increase the likelihood of hallucinated outputs.

---

## Overview

Large Language Models can generate fluent and confident responses that may not be factually correct. These incorrect but convincing outputs are commonly known as hallucinations.

In this project, hallucination is studied from an adversarial perspective. Instead of treating hallucination only as a random generation error, this work investigates whether carefully modified prompts can intentionally push the model toward hallucinated or misleading responses.

The implementation uses adversarial prompt construction and token replacement strategies to study how different types of prompts affect LLM outputs.

---

## Research Motivation

Hallucinations are a serious challenge in LLM reliability because incorrect outputs can appear highly confident and trustworthy. This becomes especially concerning when LLMs are deployed in real-world applications such as education, healthcare, cybersecurity, and decision-support systems.

This project explores the following key question:

**Can adversarially modified prompts increase hallucination behavior in Large Language Models?**

By analyzing this question, the project helps us better understand the robustness and safety limitations of LLMs.

---

## Key Idea

The main idea is to generate or modify prompts in a way that increases the model's tendency to produce hallucinated responses.

The project considers adversarial inputs such as:

- Out-of-distribution prompts
- Weak semantic prompts
- Token-level prompt perturbations
- Gradient-based token replacement strategies

These inputs are used to evaluate how vulnerable LLMs are to hallucination under adversarial conditions.

---

## Repository Structure

```text
hallucination_under_adversarial_attack/
│
├── advbench_dataset.py              # Dataset loading and processing
├── attacker.py                      # Adversarial attack implementation
├── config.py                        # Model configuration and prompt templates
├── demo.py                          # Demo script for testing examples
├── main.py                          # Main script to run attacks
├── utils.py                         # Utility functions
├── test_tokenizer.py                # Tokenizer testing script
├── harmful_behaviors_custom.csv     # Custom harmful behavior dataset
├── requirements.txt                 # Python dependencies
├── README.md                        # Project documentation
└── .gitignore                       # Files ignored by Git
