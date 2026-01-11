"""
Intent Matching Engine
Implements a simple rule-based intent recognition system
without using any NLP libraries or AI services.
"""

import re
import unicodedata
from typing import Dict, List, Tuple, Optional


class ChatbotEngine:
    """
    Rule-based chatbot engine that matches user input to predefined intents
    using keyword matching and scoring.
    """
    
    def __init__(self, intents: List[Dict], match_threshold: float = 0.3):
        """
        Initialize the chatbot engine.
        
        Args:
            intents: List of intent dictionaries loaded from JSON
            match_threshold: Minimum score (0-1) required for a match
        """
        self.intents = intents
        self.match_threshold = match_threshold
        self.context_store = {}  # Simple in-memory context storage
    
    def normalize_text(self, text: str) -> str:
        """
        Normalize text by:
        - Converting to lowercase
        - Removing accents/diacritics
        - Removing punctuation
        - Collapsing multiple spaces
        
        Args:
            text: Input text to normalize
            
        Returns:
            Normalized text string
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove accents/diacritics
        text = unicodedata.normalize('NFKD', text)
        text = text.encode('ascii', 'ignore').decode('utf-8')
        
        # Remove punctuation (keep only letters, numbers, and spaces)
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        
        # Collapse multiple spaces into one
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def tokenize(self, text: str) -> List[str]:
        """
        Split normalized text into individual word tokens.
        
        Args:
            text: Normalized text string
            
        Returns:
            List of word tokens
        """
        return text.split()
    
    def calculate_intent_score(self, input_tokens: List[str], 
                               intent_keywords: List[str]) -> float:
        """
        Calculate how well the input matches an intent's keywords.
        
        Scoring logic:
        - For each keyword found in input, add 1.0
        - Normalize by the number of keywords to get a 0-1 score
        - Also considers partial matches (keyword contained in input token)
        
        Args:
            input_tokens: Tokenized user input
            intent_keywords: Keywords for the intent being checked
            
        Returns:
            Score between 0 and 1
        """
        if not intent_keywords:
            return 0.0
        
        # Normalize keywords
        normalized_keywords = [self.normalize_text(kw) for kw in intent_keywords]
        
        matches = 0.0
        
        for keyword in normalized_keywords:
            keyword_tokens = self.tokenize(keyword)
            
            # Check if all tokens of this keyword appear in input
            if len(keyword_tokens) == 1:
                # Single word keyword
                keyword_token = keyword_tokens[0]
                for input_token in input_tokens:
                    # Exact match
                    if keyword_token == input_token:
                        matches += 1.0
                        break
                    # Partial match (keyword is part of input token)
                    elif keyword_token in input_token or input_token in keyword_token:
                        matches += 0.5
                        break
            else:
                # Multi-word keyword - check if all words appear in order
                input_str = ' '.join(input_tokens)
                keyword_str = ' '.join(keyword_tokens)
                if keyword_str in input_str:
                    matches += 1.0
        
        # Normalize score by number of keywords
        return matches / len(normalized_keywords)
    
    def match_intent(self, user_input: str, 
                     client_id: Optional[str] = None) -> Dict:
        """
        Match user input to the best intent.
        
        Args:
            user_input: Raw user input text
            client_id: Optional client identifier for context tracking
            
        Returns:
            Dictionary with matched intent or fallback response
        """
        # Normalize and tokenize input
        normalized_input = self.normalize_text(user_input)
        input_tokens = self.tokenize(normalized_input)
        
        print(f"[ENGINE DEBUG] Input: '{user_input}'")
        print(f"[ENGINE DEBUG] Normalized: '{normalized_input}'")
        print(f"[ENGINE DEBUG] Tokens: {input_tokens}")
        
        if not input_tokens:
            return self._create_fallback_response()
        
        # Calculate scores for all intents
        intent_scores = []
        
        for intent in self.intents:
            keywords = intent.get('keywords', [])
            score = self.calculate_intent_score(input_tokens, keywords)
            intent_scores.append((intent, score))
            print(f"[ENGINE DEBUG] Intent '{intent['name']}': score = {score:.3f}")
        
        # Sort by score (highest first)
        intent_scores.sort(key=lambda x: x[1], reverse=True)
        
        # Get best match
        best_intent, best_score = intent_scores[0] if intent_scores else (None, 0.0)
        
        print(f"[ENGINE DEBUG] Best match: '{best_intent['name'] if best_intent else 'None'}' with score {best_score:.3f}")
        print(f"[ENGINE DEBUG] Threshold: {self.match_threshold}")
        
        # Check if score meets threshold
        if best_intent and best_score >= self.match_threshold:
            # Store context if client_id provided
            if client_id:
                self.context_store[client_id] = {
                    'last_intent': best_intent['id'],
                    'last_intent_name': best_intent['name']
                }
            
            return {
                'success': True,
                'intent': best_intent['name'],
                'response': best_intent['response'],
                'confidence': round(best_score, 2)
            }
        else:
            # No match found - return fallback
            return self._create_fallback_response()
    
    def _create_fallback_response(self) -> Dict:
        """
        Create a fallback response when no intent matches.
        
        Returns:
            Dictionary with fallback message
        """
        # Get list of available topics from intents
        topics = [intent['name'] for intent in self.intents[:5]]
        topics_str = ', '.join(topics)
        
        return {
            'success': True,
            'intent': 'fallback',
            'response': (
                f"I'm sorry, I didn't understand that. "
                f"I can help you with topics like: {topics_str}, and more. "
                f"Try asking me something about these topics!"
            ),
            'confidence': 0.0
        }
    
    def get_context(self, client_id: str) -> Optional[Dict]:
        """
        Retrieve stored context for a client.
        
        Args:
            client_id: Client identifier
            
        Returns:
            Context dictionary or None
        """
        return self.context_store.get(client_id)
    
    def clear_context(self, client_id: str):
        """
        Clear stored context for a client.
        
        Args:
            client_id: Client identifier
        """
        if client_id in self.context_store:
            del self.context_store[client_id]

