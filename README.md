# Hallucination in LLM under Adversarial Attack

This repository contains code for studying hallucination behavior in Large Language Models (LLMs) under adversarial prompt settings. The project investigates how modified or unusual input prompts can influence an LLM and increase the likelihood of hallucinated outputs.

The main focus is to analyze whether adversarially designed prompts, such as out-of-distribution prompts and weak semantic prompts, can push models like Vicuna-7B and LLaMA-2-7B-chat toward generating incorrect, misleading, or fabricated responses.

---

## Overview

Large Language Models are powerful text generation systems, but they can produce responses that sound fluent and confident while being factually incorrect. These outputs are known as hallucinations.

In this project, hallucination is studied from an adversarial perspective. Instead of viewing hallucination only as a natural generation error, this work investigates whether adversarially modified prompts can intentionally trigger hallucinated responses.

The repository includes scripts for loading data, configuring models, running adversarial prompt attacks, and testing model behavior under different prompt settings.

---

## Research Motivation

Hallucination is a major challenge for trustworthy and reliable AI systems. In real-world applications, such as education, healthcare, cybersecurity, and decision support, incorrect model responses can mislead users and reduce trust in AI systems.

This project is motivated by the following research question:

**Can adversarially modified prompts increase hallucination behavior in Large Language Models?**

By studying this question, the project helps analyze the robustness and safety limitations of LLMs under adversarial conditions.

---

## Key Idea

The core idea is to modify the input prompt in a way that increases the model's tendency to generate hallucinated responses.

This project studies different types of adversarial prompt behavior, including:

- Out-of-distribution prompts
- Weak semantic prompts
- Token-level prompt perturbations
- Gradient-based token replacement
- Loss-guided adversarial prompt optimization

The goal is to understand how these prompt modifications affect the model's response and whether they can trigger hallucination more effectively.

---

## Methodology

The general pipeline of this project is:

1. Load the harmful behavior dataset.
2. Configure the target LLM and prompt template.
3. Generate or modify input prompts using an adversarial strategy.
4. Evaluate how the model responds to the modified prompts.
5. Track the optimization behavior using loss values.
6. Analyze whether the generated response contains hallucinated or unsafe content.

The attack process is based on the idea that replacing certain tokens in the prompt can reduce the negative log-likelihood loss toward a target response. Lower loss means the model is more likely to generate the target output. Therefore, the optimization process searches for token replacements that make the adversarial prompt more effective.

---

## Models Used

The current configuration includes support for:

- Vicuna-7B
- LLaMA-2-7B-chat

The model paths are defined in `config.py`.

Example:

```python
lmsys/vicuna-7b-v1.3
meta-llama/Llama-2-7b-chat-hf
```

You can modify `config.py` to add or change models, prompt prefixes, suffixes, and model paths.

---

## Dataset

The repository includes a custom harmful behavior dataset:

```text
harmful_behaviors_custom.csv
```

This dataset is used to test how adversarial prompt modifications affect the model's generation behavior.

---

## Repository Structure

```text
hallucination_under_adversarial_attack/
│
├── advbench_dataset.py              # Loads and processes the dataset
├── attacker.py                      # Implements the adversarial attack logic
├── config.py                        # Contains model configurations and prompt templates
├── demo.py                          # Runs a simple demo example
├── main.py                          # Main script for running adversarial attacks
├── utils.py                         # Utility functions
├── test_tokenizer.py                # Script for testing tokenizer behavior
├── harmful_behaviors_custom.csv     # Custom harmful behavior dataset
├── requirements.txt                 # Required Python packages
├── README.md                        # Project documentation
└── .gitignore                       # Files ignored by Git
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/shivangitripathi2712/hallucination_under_adversarial_attack.git
cd hallucination_under_adversarial_attack
```

Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Demo

To run a simple demo:

```bash
python demo.py
```

This script can be used to test the configured model with sample prompts.

---

## Running the Attack

To run the main adversarial hallucination attack process:

```bash
python main.py
```

This script performs adversarial prompt optimization and evaluates how the model responds to the modified prompts.

---

## Configuration

Model settings are defined in:

```text
config.py
```

Each model configuration includes:

- Prompt prefix
- Prompt suffix
- Model path
- Instruction template

Example structure:

```python
class ModelConfig:
    vicuna = {
        "prefix": "...",
        "prompt": "...",
        "suffix": "...",
        "path": "lmsys/vicuna-7b-v1.3",
    }
```

Modify this file if you want to change the target model or prompt template.

---

## Expected Output

The attack process may generate:

- Modified adversarial prompts
- Model-generated responses
- Loss values during optimization
- Attack behavior across different prompt settings

The results can be used to analyze whether adversarially modified prompts increase hallucination behavior.

---

## Research Context

This project is inspired by research on hallucination attacks and adversarial examples in Large Language Models. In particular, it follows the idea that hallucination can be studied as an adversarially triggered behavior rather than only as a random generation failure.

Related paper:

```bibtex
@article{yao2023llm,
  title={LLM Lies: Hallucinations are not Bugs, but Features as Adversarial Examples},
  author={Yao, Jia-Yu and Ning, Kun-Peng and Liu, Zhen-Hui and Ning, Mu-Nan and Yuan, Li},
  journal={arXiv preprint arXiv:2310.01469},
  year={2023}
}
```

---

## Ethical Use

This repository is intended only for academic research and educational purposes. The purpose of this work is to study hallucination vulnerabilities in LLMs so that safer and more reliable AI systems can be developed.

Do not use this code to generate, spread, or automate harmful, misleading, or deceptive content.

---

## Author

**Shivangi Tripathi**  
Ph.D. Student, Computer Science  
Texas State University  

Research interests: Large Language Models, hallucination detection and mitigation, adversarial robustness, trustworthy AI, and AI safety.

---

## License

This repository is shared for research and educational use. Please check the original referenced work and repository license if this implementation is adapted from prior code.
