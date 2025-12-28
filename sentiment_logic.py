import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import re
import string

class SentimentAnalyzer:
    def __init__(self):
        """
        Initialize the Sentiment Analyzer.
        Ensures all necessary NLTK data is downloaded.
        """
        self._download_nltk_resources()
        self.sia = SentimentIntensityAnalyzer()
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))

    def _download_nltk_resources(self):
        """
        Downloads required NLTK data if not already present.
        """
        resources = ['vader_lexicon', 'punkt', 'stopwords', 'wordnet', 'omw-1.4']
        for resource in resources:
            try:
                nltk.data.find(f'tokenizers/{resource}')
            except LookupError:
                try:
                    nltk.data.find(f'corpora/{resource}')
                except LookupError:
                     try:
                        nltk.data.find(f'sentiment/{resource}')
                     except LookupError:
                        print(f"Downloading NLTK resource: {resource}")
                        nltk.download(resource, quiet=True)

    def preprocess_text(self, text):
        """
        Preprocesses text for analysis.
        Steps:
        1. Convert to lowercase.
        2. Remove URLs, mentions, hashtags.
        3. Remove punctuation.
        4. Tokenize.
        5. Remove stopwords.
        6. Lemmatize.
        """
        if not text:
            return ""

        # 1. Lowercase
        text = text.lower()

        # 2. Remove URLs, mentions, hashtags
        text = re.sub(r'http\S+|www\.\S+|https\S+', '', text, flags=re.MULTILINE)
        text = re.sub(r'@\w+', '', text)
        text = re.sub(r'#\w+', '', text)

        # 3. Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))

        # 4. Tokenize
        try:
             tokens = word_tokenize(text)
        except LookupError:
             # Fallback if punkt fails or not found (though _download_should catch it)
             tokens = text.split()

        # 5 & 6. Remove stopwords and Lemmatize
        cleaned_tokens = [
            self.lemmatizer.lemmatize(token) 
            for token in tokens 
            if token not in self.stop_words
        ]

        return " ".join(cleaned_tokens)

    def analyze(self, text):
        """
        Analyzes the sentiment of the text.
        Returns a dictionary with label, score, and explanation.
        """
        # Get Polarity Scores
        scores = self.sia.polarity_scores(text)
        compound_score = scores['compound']

        # Determine Label
        if compound_score >= 0.05:
            sentiment = "Positive"
        elif compound_score <= -0.05:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        return {
            "sentiment": sentiment,
            "score": compound_score,
            "breakdown": scores,  # pos, neg, neu
            "explanation": self._generate_explanation(sentiment, scores)
        }

    def _generate_explanation(self, sentiment, scores):
        """Generates a simple explanation based on scores."""
        if sentiment == "Positive":
            return f"The text is positive (Score: {scores['compound']:.2f}). It has {scores['pos']*100:.1f}% positive content."
        elif sentiment == "Negative":
            return f"The text is negative (Score: {scores['compound']:.2f}). It has {scores['neg']*100:.1f}% negative content."
        else:
            return f"The text is neutral (Score: {scores['compound']:.2f}). It lacks strong positive or negative emotion."

if __name__ == "__main__":
    # Simple test
    analyzer = SentimentAnalyzer()
    sample = "I love this project! It is amazing."
    cleaned = analyzer.preprocess_text(sample)
    result = analyzer.analyze(sample)
    print(f"Original: {sample}")
    print(f"Cleaned: {cleaned}")
    print(f"Result: {result}")
