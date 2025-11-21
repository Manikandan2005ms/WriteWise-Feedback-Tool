"""
Configuration examples for WriteWise
Edit these settings for different use cases
"""

# ==============================================================================
# MODEL CONFIGURATION
# ==============================================================================

# BERT Model for Grammar Analysis
BERT_CONFIG = {
    "model": "textattack/bert-base-uncased-CoLA",
    # Alternative options:
    # "model": "distilbert-base-uncased",  # Faster but less accurate
    # "model": "bert-base-uncased",         # More accurate but slower
    "tokenizer": "textattack/bert-base-uncased-CoLA",
    "device": -1,  # -1 for CPU, 0 for GPU
    "truncation": True,
    "max_length": 512
}

# T5 Model for Text Improvement
T5_CONFIG = {
    "model": "t5-base",
    # Alternative options:
    # "model": "t5-small",      # Faster (300MB)
    # "model": "t5-large",      # More accurate (3GB)
    "tokenizer": "t5-base",
    "device": -1,  # -1 for CPU, 0 for GPU
    "max_length": 512,
    "generation_config": {
        "num_beams": 4,
        "early_stopping": True,
        "num_return_sequences": 1,
        "do_sample": False
    }
}

# ==============================================================================
# SCORING WEIGHTS
# ==============================================================================

# Customize how the overall score is calculated
SCORING_WEIGHTS = {
    "readability": 0.35,   # Flesch Reading Ease importance
    "grammar": 0.35,       # Grammar acceptability importance
    "vocabulary": 0.20,    # Vocabulary richness importance
    "structure": 0.10      # Text structure importance
}

# Alternative weight distributions for different use cases:

# For academic writing (emphasize readability)
WEIGHTS_ACADEMIC = {
    "readability": 0.40,
    "grammar": 0.35,
    "vocabulary": 0.20,
    "structure": 0.05
}

# For creative writing (emphasize vocabulary)
WEIGHTS_CREATIVE = {
    "readability": 0.25,
    "grammar": 0.30,
    "vocabulary": 0.35,
    "structure": 0.10
}

# For technical writing (balance all)
WEIGHTS_TECHNICAL = {
    "readability": 0.30,
    "grammar": 0.30,
    "vocabulary": 0.25,
    "structure": 0.15
}

# ==============================================================================
# TEXT ANALYSIS PARAMETERS
# ==============================================================================

# Minimum essay length requirements
TEXT_VALIDATION = {
    "min_length": 50,           # Minimum characters
    "min_sentences": 1,         # Minimum sentences
    "min_words": 5,             # Minimum words
    "max_length": 50000         # Maximum characters for processing
}

# Sentence analysis settings
SENTENCE_ANALYSIS = {
    "min_sentence_length": 3,   # Skip very short fragments
    "truncate_at": 512,         # BERT token limit
}

# Readability calculation settings
READABILITY_CONFIG = {
    "include_scores": [
        "flesch_ease",
        "flesch_grade",
        "gunning_fog",
        "smog_index",
        "ari",
        "dale_chall",
        "text_standard",
        "linsear_write"
    ],
    "primary_score": "flesch_ease"  # Used for overall grading
}

# ==============================================================================
# UI CONFIGURATION
# ==============================================================================

# Streamlit page configuration
STREAMLIT_CONFIG = {
    "page_title": "WriteWise - Essay Feedback Tool",
    "page_icon": "✍️",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Grade display colors
GRADE_COLORS = {
    "A": "grade-a",   # Green
    "B": "grade-b",   # Blue
    "C": "grade-c",   # Pink
    "D": "grade-d",   # Orange
    "F": "grade-f"    # Red
}

# Analysis result tabs
RESULT_TABS = [
    "📖 Structure",
    "🔤 Grammar",
    "📊 Readability",
    "🎯 Vocabulary",
    "✨ Improvements"
]

# ==============================================================================
# PERFORMANCE SETTINGS
# ==============================================================================

# Cache settings
CACHE_CONFIG = {
    "cache_resource_decorator": True,  # Use @st.cache_resource
    "ttl": 3600  # Cache TTL in seconds (1 hour)
}

# Session history
SESSION_CONFIG = {
    "max_history_items": 10,  # Keep last 10 analyses
    "store_history": True     # Enable session history
}

# Processing timeouts
TIMEOUT_CONFIG = {
    "bert_analysis_timeout": 120,     # Seconds
    "t5_generation_timeout": 120,     # Seconds
    "overall_analysis_timeout": 300   # Seconds
}

# ==============================================================================
# FEATURE FLAGS
# ==============================================================================

FEATURES = {
    "enable_grammar_analysis": True,
    "enable_text_improvement": True,
    "enable_readability_analysis": True,
    "enable_vocabulary_analysis": True,
    "enable_structure_analysis": True,
    "enable_download_report": True,
    "enable_session_history": True,
    "enable_balloons_animation": True,
    "enable_visualization": True
}

# ==============================================================================
# GRADING RULES
# ==============================================================================

# Thresholds for grade assignment
GRADING_THRESHOLDS = {
    "A": 90,  # 90-100
    "B": 80,  # 80-89
    "C": 70,  # 70-79
    "D": 60,  # 60-69
    "F": 0    # 0-59
}

# Grade feedback messages
GRADE_MESSAGES = {
    "A": "Excellent writing! Your essay is well-structured with strong vocabulary and grammar.",
    "B": "Very good writing! Your essay demonstrates solid writing skills.",
    "C": "Good writing! Your essay has a solid foundation.",
    "D": "Fair writing. Your essay has potential but needs improvement.",
    "F": "Your essay needs significant improvement."
}

# Recommendations for each grade
GRADE_RECOMMENDATIONS = {
    "A": "Ready to submit! Consider minor polishing touches.",
    "B": "Make a few minor adjustments to improve clarity and flow.",
    "C": "Focus on improving grammar and expanding vocabulary in key areas.",
    "D": "Review grammar issues, improve sentence structure, and enhance vocabulary.",
    "F": "Focus on grammar, sentence construction, and clear organization. Consider revising major sections."
}

# ==============================================================================
# EXPORT CONFIGURATION
# ==============================================================================

EXPORT_CONFIG = {
    "include_metrics": True,
    "include_issues": True,
    "include_recommendations": True,
    "include_improved_text": True,
    "format": "text",  # "text" or "json" (future enhancement)
    "filename_template": "writewise_feedback_{timestamp}.txt"
}

# ==============================================================================
# ADVANCED OPTIONS
# ==============================================================================

# For developers: enable detailed logging
DEBUG_CONFIG = {
    "verbose_logging": False,
    "print_model_info": False,
    "print_processing_time": False,
    "save_intermediate_results": False
}

# Batch processing settings (future feature)
BATCH_CONFIG = {
    "enable_batch_processing": False,
    "batch_size": 10,
    "batch_timeout": 600
}

# ==============================================================================
# USAGE EXAMPLES
# ==============================================================================

"""
Example 1: Use for Academic Writing
=====================================
from config import WEIGHTS_ACADEMIC
scoring_weights = WEIGHTS_ACADEMIC  # Higher weight on readability

Example 2: Use T5-Small for Faster Processing
==============================================
from config import T5_CONFIG
T5_CONFIG["model"] = "t5-small"  # Faster inference

Example 3: Enable GPU Processing
=================================
from config import BERT_CONFIG, T5_CONFIG
BERT_CONFIG["device"] = 0
T5_CONFIG["device"] = 0

Example 4: Adjust Grading Thresholds
====================================
from config import GRADING_THRESHOLDS
GRADING_THRESHOLDS["A"] = 85  # More strict grading

Example 5: Custom Feedback Messages
===================================
from config import GRADE_MESSAGES
GRADE_MESSAGES["A"] = "Your essay is absolutely stellar!"
"""

# ==============================================================================
# SYSTEM RECOMMENDATIONS
# ==============================================================================

"""
For Optimal Performance:
========================

1. GPU Acceleration
   - Set device=0 in BERT_CONFIG and T5_CONFIG
   - Requires: CUDA-capable GPU + PyTorch with CUDA
   - Speedup: 3-5x faster

2. Smaller Models for Speed
   - Use t5-small instead of t5-base
   - Use distilbert for BERT
   - Trade-off: Slightly less accurate but much faster

3. Memory Optimization
   - Limit max_length to 256 if memory constrained
   - Use CPU mode on machines with <8GB RAM
   - Close other applications during analysis

4. Production Deployment
   - Set verbose_logging = False
   - Enable cache with ttl settings
   - Use load balancing for concurrent requests
   - Monitor memory usage

5. Academic Use
   - Use WEIGHTS_ACADEMIC for better alignment
   - Increase primary readability score importance
   - Provide teacher customization option
"""
