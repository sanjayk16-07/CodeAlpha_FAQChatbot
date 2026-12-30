# CodeAlpha FAQ Chatbot 🤖

A Python-based FAQ Chatbot built using Natural Language Processing (NLP) techniques. It identifies the most relevant answers to user questions using TF-IDF vectorization and Cosine Similarity.

## Features

- Interactive web-based chatbot interface using Streamlit.
- FAQ dataset stored in JSON format.
- Text preprocessing and cleaning.
- TF-IDF vectorization for text representation.
- Cosine Similarity for matching user questions.
- Similarity score display.
- Fallback responses for unmatched questions.
- Chat history and clear chat functionality.

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF
- Cosine Similarity
- JSON

## Project Structure

```text
CodeAlpha_FAQChatbot/
├── data/
│   └── faqs.json
├── chatbot.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd CodeAlpha_FAQChatbot
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```bash
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

## How It Works

1. Loads frequently asked questions from a JSON dataset.
2. Preprocesses the questions using text cleaning.
3. Converts FAQ questions into numerical vectors using TF-IDF.
4. Compares user input against stored questions using Cosine Similarity.
5. Returns the most relevant answer.

## Project

Developed as part of the CodeAlpha Python Programming Internship – Task 2: Chatbot for FAQs.