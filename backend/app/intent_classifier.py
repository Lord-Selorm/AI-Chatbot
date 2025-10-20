"""
Intent Classification using Machine Learning
Demonstrates supervised learning with scikit-learn
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import numpy as np
from typing import Dict, List, Tuple
import pickle
import os

from .nlp_processor import get_nlp_processor
from .models import IntentType


class IntentClassifier:
    """
    Machine Learning based Intent Classifier
    
    Demonstrates:
    - Text vectorization (TF-IDF)
    - Classification (Naive Bayes)
    - Model training and evaluation
    - Probability estimation
    """
    
    def __init__(self):
        self.nlp = get_nlp_processor()
        self.pipeline = None
        self.is_trained = False
        self.classes = []
        
        # Training data - In production, load from database
        self.training_data = self._get_training_data()
    
    def _get_training_data(self) -> List[Tuple[str, str]]:
        """
        Get training data for intent classification
        
        Format: (text, intent_label)
        
        In production:
        - Load from database
        - Use much larger dataset
        - Implement data augmentation
        """
        return [
            # Greetings
            ("hello", "greeting"),
            ("hi there", "greeting"),
            ("hey", "greeting"),
            ("good morning", "greeting"),
            ("good evening", "greeting"),
            ("howdy", "greeting"),
            ("greetings", "greeting"),
            ("what's up", "greeting"),
            ("yo", "greeting"),
            ("hiya", "greeting"),
            
            # Questions
            ("what is your name", "question"),
            ("how does this work", "question"),
            ("can you help me", "question"),
            ("what can you do", "question"),
            ("why is this happening", "question"),
            ("where can i find", "question"),
            ("when will it be ready", "question"),
            ("who are you", "question"),
            ("how are you", "question"),
            ("what time is it", "question"),
            ("tell me about yourself", "question"),
            ("explain this to me", "question"),
            
            # Commands
            ("show me the results", "command"),
            ("open the file", "command"),
            ("start the process", "command"),
            ("stop it", "command"),
            ("delete this", "command"),
            ("save my work", "command"),
            ("send the email", "command"),
            ("create a new document", "command"),
            ("update the information", "command"),
            ("cancel the order", "command"),
            
            # Feedback
            ("that's great", "feedback"),
            ("thank you", "feedback"),
            ("thanks", "feedback"),
            ("awesome", "feedback"),
            ("perfect", "feedback"),
            ("not what i wanted", "feedback"),
            ("this is wrong", "feedback"),
            ("excellent", "feedback"),
            ("good job", "feedback"),
            ("appreciate it", "feedback"),
            
            # Chitchat
            ("how's the weather", "chitchat"),
            ("tell me a joke", "chitchat"),
            ("what's your favorite color", "chitchat"),
            ("do you like music", "chitchat"),
            ("that's interesting", "chitchat"),
            ("i'm bored", "chitchat"),
            ("what do you think", "chitchat"),
            ("really", "chitchat"),
            ("cool", "chitchat"),
            ("nice", "chitchat"),
            
            # Farewells
            ("goodbye", "farewell"),
            ("bye", "farewell"),
            ("see you later", "farewell"),
            ("talk to you soon", "farewell"),
            ("have a nice day", "farewell"),
            ("catch you later", "farewell"),
            ("take care", "farewell"),
            ("until next time", "farewell"),
        ]
    
    def train(self):
        """
        Train the intent classification model
        
        Steps:
        1. Prepare training data
        2. Create TF-IDF vectorizer
        3. Train Naive Bayes classifier
        4. Evaluate performance
        """
        print("🎓 Training intent classifier...")
        
        # Prepare data
        texts = [text for text, _ in self.training_data]
        labels = [label for _, label in self.training_data]
        
        # Create pipeline
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=1000,
                ngram_range=(1, 2),  # Unigrams and bigrams
                lowercase=True,
                strip_accents='unicode'
            )),
            ('classifier', MultinomialNB(alpha=0.1))
        ])
        
        # Train model
        self.pipeline.fit(texts, labels)
        self.classes = self.pipeline.classes_.tolist()
        self.is_trained = True
        
        # Evaluate on training data (in production, use separate test set)
        predictions = self.pipeline.predict(texts)
        accuracy = accuracy_score(labels, predictions)
        
        print(f"✅ Model trained with {len(texts)} samples")
        print(f"📊 Training accuracy: {accuracy:.2%}")
        print(f"🎯 Classes: {', '.join(self.classes)}")
        
        return accuracy
    
    def predict(self, text: str) -> Tuple[str, float, Dict[str, float]]:
        """
        Predict intent for given text
        
        Returns:
            - predicted_intent: Most likely intent
            - confidence: Probability of predicted intent
            - all_probabilities: Probabilities for all intents
        """
        if not self.is_trained:
            self.train()
        
        # Get probabilities for all classes
        probabilities = self.pipeline.predict_proba([text])[0]
        
        # Create probability dictionary
        prob_dict = {
            intent: float(prob)
            for intent, prob in zip(self.classes, probabilities)
        }
        
        # Get prediction and confidence
        predicted_idx = np.argmax(probabilities)
        predicted_intent = self.classes[predicted_idx]
        confidence = float(probabilities[predicted_idx])
        
        return predicted_intent, confidence, prob_dict
    
    def classify(self, text: str) -> Dict:
        """
        Classify text and return structured result
        
        Returns dictionary with:
        - intent: Predicted intent
        - confidence: Confidence score
        - all_probabilities: All class probabilities
        """
        intent, confidence, all_probs = self.predict(text)
        
        return {
            "intent": intent,
            "confidence": confidence,
            "all_probabilities": all_probs
        }
    
    def add_training_sample(self, text: str, intent: str):
        """
        Add new training sample and retrain
        
        Demonstrates online learning capability
        """
        self.training_data.append((text, intent))
        # In production, batch updates for efficiency
        if len(self.training_data) % 10 == 0:  # Retrain every 10 samples
            self.train()
    
    def save_model(self, filepath: str):
        """Save trained model to disk"""
        if not self.is_trained:
            raise ValueError("Model must be trained before saving")
        
        with open(filepath, 'wb') as f:
            pickle.dump({
                'pipeline': self.pipeline,
                'classes': self.classes,
                'training_data': self.training_data
            }, f)
        
        print(f"💾 Model saved to {filepath}")
    
    def load_model(self, filepath: str):
        """Load trained model from disk"""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Model file not found: {filepath}")
        
        with open(filepath, 'rb') as f:
            data = pickle.load(f)
            self.pipeline = data['pipeline']
            self.classes = data['classes']
            self.training_data = data['training_data']
            self.is_trained = True
        
        print(f"📂 Model loaded from {filepath}")
    
    def evaluate(self, test_data: List[Tuple[str, str]]) -> Dict:
        """
        Evaluate model on test data
        
        Returns metrics:
        - accuracy
        - per-class precision, recall, f1
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before evaluation")
        
        texts = [text for text, _ in test_data]
        true_labels = [label for _, label in test_data]
        
        predictions = self.pipeline.predict(texts)
        accuracy = accuracy_score(true_labels, predictions)
        
        report = classification_report(
            true_labels,
            predictions,
            output_dict=True,
            zero_division=0
        )
        
        return {
            "accuracy": accuracy,
            "classification_report": report
        }


# Singleton instance
_intent_classifier = None

def get_intent_classifier() -> IntentClassifier:
    """Get singleton intent classifier instance"""
    global _intent_classifier
    if _intent_classifier is None:
        _intent_classifier = IntentClassifier()
    return _intent_classifier
