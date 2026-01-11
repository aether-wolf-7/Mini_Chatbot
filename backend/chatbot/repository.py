"""
Intent Repository
Handles loading and managing intent data from JSON file.
"""

import json
import os
from typing import List, Dict


class IntentRepository:
    """
    Repository for loading and accessing intent data.
    """
    
    def __init__(self, intents_file_path: str):
        """
        Initialize the repository with the path to intents JSON file.
        
        Args:
            intents_file_path: Path to the intents.json file
        """
        self.intents_file_path = intents_file_path
        self.intents = []
    
    def load_intents(self) -> List[Dict]:
        """
        Load intents from JSON file.
        
        Returns:
            List of intent dictionaries
            
        Raises:
            FileNotFoundError: If intents file doesn't exist
            json.JSONDecodeError: If JSON is malformed
        """
        if not os.path.exists(self.intents_file_path):
            raise FileNotFoundError(
                f"Intents file not found: {self.intents_file_path}"
            )
        
        with open(self.intents_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Validate that we have intents
        if 'intents' not in data:
            raise ValueError("JSON file must contain 'intents' key")
        
        self.intents = data['intents']
        
        # Validate each intent has required fields
        for intent in self.intents:
            self._validate_intent(intent)
        
        return self.intents
    
    def _validate_intent(self, intent: Dict):
        """
        Validate that an intent has all required fields.
        
        Args:
            intent: Intent dictionary to validate
            
        Raises:
            ValueError: If required fields are missing
        """
        required_fields = ['id', 'name', 'keywords', 'response']
        
        for field in required_fields:
            if field not in intent:
                raise ValueError(
                    f"Intent missing required field '{field}': {intent}"
                )
        
        # Validate types
        if not isinstance(intent['keywords'], list):
            raise ValueError(
                f"Intent keywords must be a list: {intent['id']}"
            )
    
    def get_intents(self) -> List[Dict]:
        """
        Get all loaded intents.
        
        Returns:
            List of intent dictionaries
        """
        return self.intents
    
    def get_intent_by_id(self, intent_id: str) -> Dict:
        """
        Get a specific intent by its ID.
        
        Args:
            intent_id: The intent ID to search for
            
        Returns:
            Intent dictionary or None if not found
        """
        for intent in self.intents:
            if intent['id'] == intent_id:
                return intent
        return None

