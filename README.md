# 🧾 Invoice Data Extractor

## 🧾 Introduction

A Python program to extract **invoice data** from **images** and **PDFs**, leveraging **AI models** such as **OpenAI**, **Local LLMs (Llama3.2)**, and **gpt-oss** to generate **structured JSON data**.

---

## 📚 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Setup](#setup)
- [Usage](#usage)
- [Example Output](#example-output)
- [Links](#links)

---

## 🧠 Overview

The **Invoice Data Extractor** automates the process of extracting structured data from invoices.  
It supports both **images** and **PDFs**, using OCR and AI-powered parsing to produce standardized JSON output.

### Core Capabilities:
- OCR-based text extraction (via [Tesseract OCR][tesseract])
- AI-assisted JSON parsing using [OpenAI API][openai]
- Automatic UTC date conversion
- Data Fields & Table extraction from invoice line items

---

## 🚀 Features

- 🧾 Extract key invoice data fields
- 📅 Convert all dates to UTC
- 🖋️ Detect and encode signatures as base64
- 📊 Parse tabular data (items, taxes, etc.)
- 🧩 Pluggable LLM backends

---


## Setup
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)

pip install openai python-dotenv pytesseract pdfplumber pillow

## Usage

./run.sh

## Input 

Images & PDFs located in the `input` directory

### Schema
[input_schema.json](./input/invoice_schema.json)
```
{
    "invoice_number": "string",
    "invoice_date_utc": "string (ISO 8601 UTC date)",
    "supplier": {
        "name": "string",
        "address": "string",
        "contact": "string",
        "tax_id": "string"
    }...
}
```

## Example Output
```
{
  "invoice_number": "POOO495",
  "invoice_date_utc": "2017-04-26T00:00:00Z",
  "supplier": {
    "name": "Taylor Dickens",
    "address": "70 Bowman St. South Windsor, CT 06074 USA",
    "contact": "Phone No: 800-123-4567, Email: john@taylorcdickens.com",
    "tax_id": ""
  },
  "buyer": {
    "name": "Boston Office",
    "address": "One Post Office Square, Suite 3600 Boston MA, 02109 USA",
    "contact": "Phone No: 800-123-4567, Attn: Patrick",
    "tax_id": ""
  },
  "items": [
    {
      "description": "Nescafe Gold Blend Coffee 70z",
      "quantity": 1,
      "unit_price": 34.99,
      "total_price": 34.99
    },
    {
      "description": "Tettley Tea Round Tea Bags 440/Pk",
      "quantity": 20.49,
      "unit_price": 1,
      "total_price": 20.49
    },
    ...
  ],
  "subtotal": 228.47,
  "taxes": [],
  "total_amount": 228.47,
  "currency": "USD",
  "payment_terms": "30 Days"
}
```

## Links

- [📦 **Repository**](https://github.com/maqboolahmedmca/invoice-data-extractor)
- [🤖 **OpenAI API Docs**](https://platform.openai.com/docs/)
- [🧠 **Ollama / Local LLMs**](https://ollama.ai/)
- [🪶 **Tesseract OCR**](https://github.com/tesseract-ocr/tesseract)
- [🐍 **Python Docs**](https://docs.python.org/3/)