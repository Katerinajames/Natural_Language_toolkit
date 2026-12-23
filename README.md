# NLTK Word Tokenization & POS Tagging Example (nltk_word_tag.py)

A simple Python script that demonstrates **word tokenization** and **Part-of-Speech (POS) tagging** using the Natural Language Toolkit (NLTK).

## Features

- Tokenizes a given English sentence into individual words
- Performs Part-of-Speech tagging on the tokens
- Prints the result as a list of `(word, tag)` tuples

## Requirements

- Python 3.7+
- NLTK library
## Installation

1. Install NLTK:
```bash
pip install nltk


# NLTK Word Tokenization Example

A simple Python script demonstrating how to perform word tokenization using the Natural Language Toolkit (NLTK).

## Description

This script takes a sample sentence and splits it into individual word tokens using NLTK's `word_tokenize()` function.

## Requirements

- Python 3.x
- NLTK library

Install NLTK using:
```bash
pip install nltk
Setup

Before running the script for the first time, you need to download the required NLTK data (tokenizer models):
python

import nltk
nltk.download('punkt')
# For newer versions of NLTK you may also need:
# nltk.download('punkt_tab')
