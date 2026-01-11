# Question Answering System

A comprehensive QA system built using BERT and transformer models for answering questions from documents.

## Overview

This project implements a Question Answering system that can:
- Load and process text documents
- Use BERT-based models for extractive QA
- Answer questions based on provided context
- Support both fine-tuned models and pre-trained models from Hugging Face

## Features

- Extractive Question Answering using BERT
- Support for custom context/documents
- Multiple model options (BERT, DistilBERT, RoBERTa)
- Easy-to-use API for answering questions
- Command-line interface for quick testing

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Python API

```python
from qa_system import QuestionAnsweringSystem

qa = QuestionAnsweringSystem()
context = "Your document text goes here..."
question = "What is the main topic?"
answer = qa.answer(question, context)
print(answer)
```

### Command Line

```bash
python main.py --context "Your context" --question "Your question"
```

## Models Used

- distilbert-base-uncased-distilled-squad (default)
- bert-base-uncased
- roberta-base

## Project Structure

```
question_answering_system/
├── qa_system/
│   ├── __init__.py
│   ├── models.py
│   ├── pipeline.py
│   └── utils.py
├── data/
│   └── sample_documents/
├── tests/
├── requirements.txt
└── main.py
```

## Learning Outcomes

- Understanding of BERT and transformer architecture
- Fine-tuning pre-trained models for QA tasks
- Working with Hugging Face transformers library
- Building end-to-end NLP pipelines

## References

- Based on freeCodeCamp LLM development course
- Uses Hugging Face transformers
- BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding
