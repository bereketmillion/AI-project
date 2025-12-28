# Social Media Sentiment Analysis System

A Python-based application that analyzes the sentiment of social media posts using Natural Language Processing (NLP). This project uses **NLTK (Natural Language Toolkit)** and the **VADER** lexicon to classify text as **Positive**, **Negative**, or **Neutral** without requiring paid APIs.

---

## 🚀 Features

- **Text Preprocessing**: Automatically cleans input text by removing URLs, handles (@), hashtags (#), punctuation, and stopwords.
- **Sentiment Classification**: Uses VADER (Valence Aware Dictionary and sEntiment Reasoner), specifically tuned for social media text.
- **Graphical User Interface (GUI)**: User-friendly desktop interface built with `Tkinter`.
- **Detailed Metrics**: Displays the sentiment label, specific polarity score, and the cleaned text used for analysis.

---

## 🛠️ Installation

1. **Prerequisites**: Ensure you have Python 3.8+ installed.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: On the first run, the application will automatically download necessary NLTK data (vader_lexicon, stopwords, punkt, wordnet).*

## 📖 Usage

1. Run the application:
   ```bash
   python main.py
   ```
2. Paste a social media post or text into the input box.
3. Click **Analyze Sentiment**.
4. View the result (Label, Confidence Score, and Explanation) at the bottom.

---

## 🧠 Theory & Implementation Details

### 1. Preprocessing Pipeline
Before analysis, raw text undergoes several cleaning steps to ensure accuracy:
- **Lowercasing**: Uniforms the text (e.g., "Good" -> "good").
- **Noise Removal**: Strips URLs, mentions, and special characters that don't contribute to sentiment.
- **Tokenization**: Splits text into individual words.
- **Stopword Removal**: Removes common words (e.g., "is", "the", "at") that carry little semantic meaning.
- **Lemmatization**: Reduces words to their base form (e.g., "running" -> "run").

### 2. VADER Analysis
We use **VADER**, a lexicon and rule-based sentiment analysis tool. It is particularly effective for social media because:
- It understands **intensity** (e.g., "good" vs "extremely good").
- It handles **capitalization** (e.g., "SAD" is more negative than "sad").
- It interprets **emojis** (e.g., "😊" increases positive score).

*Note: In this implementation, we preprocess the text first as per the project requirements, which creates a cleaner input for the model.*

---

## 🔮 Future Improvements

- **Multi-language Support**: Integrate libraries like `langdetect` to support non-English posts.
- **Visualizations**: Add a pie chart to show the distribution of Positive/Negative/Neutral words.
- **Batch Processing**: Allow users to upload a CSV file of posts for bulk analysis.

---

## 📁 Project Structure

- `main.py`: Entry point for the GUI application.
- `sentiment_logic.py`: Contains the `SentimentAnalyzer` class and NLP logic.
- `requirements.txt`: List of Python libraries required.
