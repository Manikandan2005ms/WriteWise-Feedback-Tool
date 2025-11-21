"""Result formatting and score calculation utilities."""

from typing import Dict, Any


def calculate_overall_score(
    readability_score: float,
    grammar_score: float,
    vocab_score: float,
    structure_score: float = 50
) -> float:
    """Calculate overall essay score from multiple metrics.
    
    Args:
        readability_score: Flesch Reading Ease score (0-100)
        grammar_score: Grammar acceptability percentage (0-100)
        vocab_score: Vocabulary complexity score (0-100)
        structure_score: Structure quality score (0-100)
        
    Returns:
        Overall score (0-100) with weights: readability 35%, grammar 35%, vocab 20%, structure 10%
    """
    weighted_score = (
        (readability_score * 0.35) +
        (grammar_score * 0.35) +
        (vocab_score * 0.20) +
        (structure_score * 0.10)
    )
    return round(max(0, min(100, weighted_score)), 1)


def get_grade_feedback(score: float) -> Dict[str, Any]:
    """Get feedback message and emoji based on overall score.
    
    Args:
        score: Overall essay score (0-100)
        
    Returns:
        Dictionary with grade, message, emoji, and recommendation
    """
    if score >= 90:
        return {
            "grade": "A",
            "emoji": "🌟",
            "message": "Excellent writing! Your essay is well-structured with strong vocabulary and grammar.",
            "recommendation": "Ready to submit! Consider minor polishing touches."
        }
    elif score >= 80:
        return {
            "grade": "B",
            "emoji": "✨",
            "message": "Very good writing! Your essay demonstrates solid writing skills.",
            "recommendation": "Make a few minor adjustments to improve clarity and flow."
        }
    elif score >= 70:
        return {
            "grade": "C",
            "emoji": "👍",
            "message": "Good writing! Your essay has a solid foundation.",
            "recommendation": "Focus on improving grammar and expanding vocabulary in key areas."
        }
    elif score >= 60:
        return {
            "grade": "D",
            "emoji": "📝",
            "message": "Fair writing. Your essay has potential but needs improvement.",
            "recommendation": "Review grammar issues, improve sentence structure, and enhance vocabulary."
        }
    else:
        return {
            "grade": "F",
            "emoji": "⚠️",
            "message": "Your essay needs significant improvement.",
            "recommendation": "Focus on grammar, sentence construction, and clear organization. Consider revising major sections."
        }


def format_grammar_feedback(grammar_results: list) -> Dict[str, Any]:
    """Format grammar analysis results for display.
    
    Args:
        grammar_results: List of sentence-level grammar analysis results
        
    Returns:
        Dictionary with formatted feedback
    """
    if not grammar_results:
        return {
            "acceptable_percent": 100,
            "issues_count": 0,
            "issues": []
        }
    
    issues = []
    acceptable_count = 0
    
    for result in grammar_results:
        if result.get("good", True):
            acceptable_count += 1
        else:
            issues.append({
                "sentence": result.get("sentence", ""),
                "confidence": result.get("confidence", 0),
                "label": result.get("label", "")
            })
    
    acceptable_percent = (acceptable_count / len(grammar_results) * 100) if grammar_results else 100
    
    return {
        "acceptable_percent": round(acceptable_percent, 1),
        "issues_count": len(issues),
        "issues": issues[:10]  # Limit to top 10 issues for display
    }


def format_output(
    grammar_feedback: Dict,
    readability: Dict,
    vocabulary: Dict,
    structure: Dict,
    improved_text: str,
    overall_score: float
) -> Dict[str, Any]:
    """Format all analysis results into a comprehensive output structure.
    
    Args:
        grammar_feedback: Grammar analysis results
        readability: Readability metrics
        vocabulary: Vocabulary metrics
        structure: Structure metrics
        improved_text: T5-generated improved text
        overall_score: Overall essay score
        
    Returns:
        Comprehensive formatted output dictionary
    """
    grade_info = get_grade_feedback(overall_score)
    
    return {
        "overall_score": overall_score,
        "grade": grade_info["grade"],
        "emoji": grade_info["emoji"],
        "message": grade_info["message"],
        "recommendation": grade_info["recommendation"],
        "grammar": grammar_feedback,
        "readability": readability,
        "vocabulary": vocabulary,
        "structure": structure,
        "improved_text": improved_text
    }


def export_feedback_as_text(output: Dict[str, Any], original_text: str) -> str:
    """Export analysis results as formatted text.
    
    Args:
        output: Formatted output dictionary
        original_text: Original essay text
        
    Returns:
        Text report as string
    """
    report = []
    report.append("=" * 70)
    report.append("WRITEWISE - ESSAY FEEDBACK REPORT")
    report.append("=" * 70)
    report.append("")
    
    # Overall score and grade
    report.append(f"OVERALL SCORE: {output['overall_score']}/100 [{output['grade']}] {output['emoji']}")
    report.append(f"FEEDBACK: {output['message']}")
    report.append(f"RECOMMENDATION: {output['recommendation']}")
    report.append("")
    
    # Structure
    report.append("STRUCTURE ANALYSIS")
    report.append("-" * 70)
    structure = output.get("structure", {})
    report.append(f"  Paragraphs: {structure.get('paragraph_count', 0)}")
    report.append(f"  Sentences: {structure.get('sentence_count', 0)}")
    report.append(f"  Total Words: {structure.get('word_count', 0)}")
    report.append("")
    
    # Readability
    report.append("READABILITY METRICS")
    report.append("-" * 70)
    readability = output.get("readability", {})
    report.append(f"  Flesch Reading Ease: {readability.get('flesch_ease', 0):.1f}")
    report.append(f"  Grade Level: {readability.get('text_standard', 'N/A')}")
    report.append(f"  Interpretation: {readability.get('interpretation', 'N/A')}")
    report.append("")
    
    # Vocabulary
    report.append("VOCABULARY ANALYSIS")
    report.append("-" * 70)
    vocabulary = output.get("vocabulary", {})
    report.append(f"  Unique Words: {vocabulary.get('unique_words', 0)}")
    report.append(f"  Total Words: {vocabulary.get('total_words', 0)}")
    report.append(f"  Unique Word Ratio: {vocabulary.get('unique_ratio', 0):.1f}%")
    report.append("")
    
    # Grammar
    report.append("GRAMMAR & STYLE")
    report.append("-" * 70)
    grammar = output.get("grammar", {})
    report.append(f"  Acceptable Sentences: {grammar.get('acceptable_percent', 0):.1f}%")
    if grammar.get("issues"):
        report.append(f"  Issues Found: {len(grammar.get('issues', []))}")
        for issue in grammar.get("issues", [])[:5]:
            report.append(f"    - {issue['sentence'][:80]}...")
    report.append("")
    
    # Improved version
    report.append("SUGGESTED IMPROVEMENTS")
    report.append("-" * 70)
    improved = output.get("improved_text", "")
    if improved:
        report.append(improved)
    report.append("")
    
    report.append("=" * 70)
    report.append("End of Report")
    report.append("=" * 70)
    
    return "\n".join(report)
