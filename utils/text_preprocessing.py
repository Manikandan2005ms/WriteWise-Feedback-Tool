"""Text preprocessing utilities for essay analysis."""

import re
from typing import List, Dict, Any


def split_sentences(text: str) -> List[str]:
    """Split text into sentences using regex-based approach.
    
    Args:
        text: Input text to split
        
    Returns:
        List of sentences
    """
    # Split on sentence boundaries (., !, ?)
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    # Clean and filter out empty sentences
    sentences = [s.strip() for s in sentences if s.strip()]
    return sentences


def split_paragraphs(text: str) -> List[str]:
    """Split text into paragraphs.
    
    Args:
        text: Input text to split
        
    Returns:
        List of paragraphs
    """
    # Split on double newlines or multiple spaces
    paragraphs = re.split(r'\n\s*\n', text.strip())
    paragraphs = [p.strip() for p in paragraphs if p.strip()]
    return paragraphs


def extract_words(text: str) -> List[str]:
    """Extract all words from text (lowercased).
    
    Args:
        text: Input text
        
    Returns:
        List of words
    """
    # Extract word characters, convert to lowercase
    words = re.findall(r'\b\w+\b', text.lower())
    return words


def clean_text(text: str) -> str:
    """Clean text by removing extra whitespace.
    
    Args:
        text: Input text
        
    Returns:
        Cleaned text
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    return text


def validate_text(text: str, min_length: int = 50) -> tuple[bool, str]:
    """Validate if text meets minimum requirements.
    
    Args:
        text: Input text to validate
        min_length: Minimum character length
        
    Returns:
        Tuple of (is_valid, message)
    """
    if not text or not text.strip():
        return False, "Please paste your essay."
    
    if len(text.strip()) < min_length:
        return False, f"Essay must be at least {min_length} characters. Current: {len(text.strip())}"
    
    return True, "Valid"


def get_text_stats(text: str) -> Dict[str, Any]:
    """Get basic text statistics.
    
    Args:
        text: Input text
        
    Returns:
        Dictionary with text stats
    """
    words = extract_words(text)
    sentences = split_sentences(text)
    paragraphs = split_paragraphs(text)
    
    return {
        "word_count": len(words),
        "unique_words": len(set(words)),
        "sentence_count": len(sentences),
        "paragraph_count": len(paragraphs),
        "char_count": len(text)
    }
