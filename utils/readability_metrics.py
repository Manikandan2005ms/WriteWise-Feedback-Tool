"""Readability metrics calculation using textstat."""

import textstat
from typing import Dict, Any


def calculate_readability_metrics(text: str) -> Dict[str, Any]:
    """Calculate comprehensive readability metrics for the text.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Dictionary containing various readability metrics
    """
    try:
        # Flesch Reading Ease (0-100, higher is easier)
        flesch_ease = textstat.flesch_reading_ease(text)
        flesch_ease = max(0, min(100, flesch_ease))  # Clamp to 0-100
        
        # Flesch Kincaid Grade Level
        flesch_grade = textstat.flesch_kincaid_grade(text)
        
        # Gunning Fog Index
        gunning_fog = textstat.gunning_fog(text)
        
        # SMOG Index
        smog_index = textstat.smog_index(text)
        
        # Automated Readability Index
        ari = textstat.automated_readability_index(text)
        
        # Dale-Chall Readability Score
        dale_chall = textstat.dale_chall_readability_score(text)
        
        # Text Standard (grade level estimate)
        text_standard = textstat.text_standard(text, float_output=False)
        
        # Linsear Write Formula
        linsear = textstat.linsear_write_formula(text)
        
        return {
            "flesch_ease": flesch_ease,
            "flesch_grade": flesch_grade,
            "gunning_fog": gunning_fog,
            "smog_index": smog_index,
            "ari": ari,
            "dale_chall": dale_chall,
            "text_standard": text_standard,
            "linsear_write": linsear
        }
    except Exception as e:
        return {
            "flesch_ease": 0,
            "flesch_grade": 0,
            "gunning_fog": 0,
            "smog_index": 0,
            "ari": 0,
            "dale_chall": 0,
            "text_standard": "Unknown",
            "linsear_write": 0,
            "error": str(e)
        }


def get_readability_interpretation(flesch_score: float) -> str:
    """Get human-readable interpretation of Flesch Reading Ease score.
    
    Args:
        flesch_score: Flesch Reading Ease score (0-100)
        
    Returns:
        Interpretation string
    """
    if flesch_score >= 90:
        return "Very Easy (5th grade)"
    elif flesch_score >= 80:
        return "Easy (6th grade)"
    elif flesch_score >= 70:
        return "Fairly Easy (7th grade)"
    elif flesch_score >= 60:
        return "Standard (8th-9th grade)"
    elif flesch_score >= 50:
        return "Fairly Difficult (10th-12th grade)"
    elif flesch_score >= 30:
        return "Difficult (College level)"
    else:
        return "Very Difficult (Graduate level)"


def calculate_vocabulary_metrics(text: str, words: list) -> Dict[str, Any]:
    """Calculate vocabulary complexity metrics.
    
    Args:
        text: Original text
        words: List of extracted words
        
    Returns:
        Dictionary with vocabulary metrics
    """
    if not words:
        return {
            "total_words": 0,
            "unique_words": 0,
            "unique_ratio": 0,
            "type_token_ratio": 0
        }
    
    total = len(words)
    unique = len(set(words))
    unique_ratio = (unique / total * 100) if total > 0 else 0
    
    return {
        "total_words": total,
        "unique_words": unique,
        "unique_ratio": round(unique_ratio, 2),
        "type_token_ratio": round(unique / total, 3)
    }
