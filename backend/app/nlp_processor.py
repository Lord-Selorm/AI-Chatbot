"""
NLP Processing utilities
Demonstrates text preprocessing and feature extraction
"""

import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from typing import List, Set
import string


class NLPProcessor:
    """
    Natural Language Processing utilities
    
    Demonstrates:
    - Text normalization
    - Tokenization
    - Stopword removal
    - Lemmatization
    - Feature extraction
    """
    
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words: Set[str] = set()
        self._initialize_nltk()
    
    def _initialize_nltk(self):
        """Download required NLTK data"""
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords', quiet=True)
        
        try:
            nltk.data.find('corpora/wordnet')
        except LookupError:
            nltk.download('wordnet', quiet=True)
        
        try:
            nltk.data.find('corpora/omw-1.4')
        except LookupError:
            nltk.download('omw-1.4', quiet=True)
        
        self.stop_words = set(stopwords.words('english'))
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text
        
        Steps:
        1. Convert to lowercase
        2. Remove URLs
        3. Remove special characters
        4. Remove extra whitespace
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove mentions and hashtags (social media style)
        text = re.sub(r'@\w+|#\w+', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text.strip()
    
    def tokenize(self, text: str) -> List[str]:
        """
        Tokenize text into words
        
        Uses NLTK's word tokenizer for better handling of punctuation
        """
        try:
            tokens = word_tokenize(text)
            return tokens
        except Exception:
            # Fallback to simple split if NLTK fails
            return text.split()
    
    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """
        Remove common stopwords that don't carry much meaning
        
        Keeps: nouns, verbs, adjectives, adverbs
        Removes: articles, prepositions, conjunctions
        """
        return [token for token in tokens if token.lower() not in self.stop_words]
    
    def remove_punctuation(self, tokens: List[str]) -> List[str]:
        """Remove punctuation from tokens"""
        return [token for token in tokens if token not in string.punctuation]
    
    def lemmatize(self, tokens: List[str]) -> List[str]:
        """
        Lemmatize tokens to their base form
        
        Examples:
        - running -> run
        - better -> good
        - was -> be
        """
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def preprocess(self, text: str, remove_stops: bool = True) -> List[str]:
        """
        Complete preprocessing pipeline
        
        Args:
            text: Input text
            remove_stops: Whether to remove stopwords
        
        Returns:
            List of processed tokens
        """
        # Clean text
        text = self.clean_text(text)
        
        # Tokenize
        tokens = self.tokenize(text)
        
        # Remove punctuation
        tokens = self.remove_punctuation(tokens)
        
        # Remove stopwords (optional)
        if remove_stops:
            tokens = self.remove_stopwords(tokens)
        
        # Lemmatize
        tokens = self.lemmatize(tokens)
        
        # Filter empty tokens
        tokens = [t for t in tokens if t.strip()]
        
        return tokens
    
    def extract_keywords(self, text: str, top_n: int = 5) -> List[str]:
        """
        Extract key terms from text
        
        Simple frequency-based extraction
        In production, consider TF-IDF or TextRank
        """
        tokens = self.preprocess(text, remove_stops=True)
        
        # Count frequency
        freq = {}
        for token in tokens:
            freq[token] = freq.get(token, 0) + 1
        
        # Sort by frequency
        sorted_tokens = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        
        # Return top N
        return [token for token, _ in sorted_tokens[:top_n]]
    
    def get_word_count(self, text: str) -> int:
        """Get word count"""
        return len(self.tokenize(text))
    
    def get_sentence_count(self, text: str) -> int:
        """Get sentence count"""
        sentences = re.split(r'[.!?]+', text)
        return len([s for s in sentences if s.strip()])
    
    def calculate_text_stats(self, text: str) -> dict:
        """
        Calculate various text statistics
        
        Useful for:
        - Input validation
        - Feature engineering
        - Analytics
        """
        tokens = self.tokenize(text)
        words = [t for t in tokens if t not in string.punctuation]
        
        return {
            "char_count": len(text),
            "word_count": len(words),
            "sentence_count": self.get_sentence_count(text),
            "avg_word_length": sum(len(w) for w in words) / len(words) if words else 0,
            "unique_words": len(set(words)),
            "lexical_diversity": len(set(words)) / len(words) if words else 0
        }


# Singleton instance
_nlp_processor = None

def get_nlp_processor() -> NLPProcessor:
    """Get singleton NLP processor instance"""
    global _nlp_processor
    if _nlp_processor is None:
        _nlp_processor = NLPProcessor()
    return _nlp_processor
