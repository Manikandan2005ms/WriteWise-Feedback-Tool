"""
WriteWise: Lite Demo Version (Without BERT/T5 - For Testing UI Only)
This version allows you to test the interface while ML models install
"""

import warnings
warnings.filterwarnings("ignore")

import streamlit as st
import time
from datetime import datetime

# ============================================================================
# DEMO FUNCTIONS (Simulated Analysis)
# ============================================================================

def demo_analyze_grammar(text):
    """Simulate grammar analysis"""
    sentences = text.split('.')
    results = []
    for sent in sentences:
        if sent.strip():
            results.append({
                "sentence": sent.strip(),
                "confidence": 0.85 if len(sent.split()) > 3 else 0.60,
                "good": len(sent.split()) > 3
            })
    return results, (sum(1 for r in results if r['good']) / len(results) * 100) if results else 0

def demo_improve_text(text):
    """Simulate text improvement"""
    return f"[IMPROVED VERSION]\n{text}\n\n(This is a demo - install transformers for real T5 suggestions)"

def demo_readability(text):
    """Simulate readability metrics"""
    word_count = len(text.split())
    return {
        "flesch_ease": min(100, 60 + (word_count % 40)),
        "flesch_grade": 8,
        "gunning_fog": 9,
        "smog_index": 9,
        "ari": 8,
        "dale_chall": 8.5,
        "text_standard": "8th-9th Grade",
        "linsear_write": 8,
        "interpretation": "Standard (8th-9th grade)"
    }

def demo_analyze(text):
    """Complete demo analysis"""
    if len(text) < 50:
        return {"error": "Please paste at least 50 characters"}
    
    words = text.split()
    unique_words = len(set(word.lower() for word in words))
    
    grammar_results, grammar_score = demo_analyze_grammar(text)
    readability = demo_readability(text)
    improved = demo_improve_text(text)
    
    vocab_score = (unique_words / len(words) * 100) if words else 0
    overall_score = (grammar_score * 0.35 + vocab_score * 0.20 + 70 * 0.35 + 75 * 0.10)
    
    grade = "A" if overall_score >= 90 else "B" if overall_score >= 80 else "C" if overall_score >= 70 else "D" if overall_score >= 60 else "F"
    
    return {
        "overall_score": round(overall_score, 1),
        "grade": grade,
        "emoji": "🌟" if grade == "A" else "✨" if grade == "B" else "👍" if grade == "C" else "📝" if grade == "D" else "⚠️",
        "message": f"Demo analysis - Grade {grade}",
        "recommendation": "Install full version for BERT grammar analysis and T5 text improvement",
        "grammar": {"acceptable_percent": grammar_score, "issues_count": len([r for r in grammar_results if not r['good']]), "issues": grammar_results[:5]},
        "readability": readability,
        "vocabulary": {"total_words": len(words), "unique_words": unique_words, "unique_ratio": vocab_score},
        "structure": {"paragraph_count": len([p for p in text.split('\n\n') if p.strip()]), "sentence_count": len([s for s in text.split('.') if s.strip()]), "word_count": len(words), "char_count": len(text)},
        "improved_text": improved
    }

# ============================================================================
# STREAMLIT UI
# ============================================================================

def main():
    st.set_page_config(
        page_title="WriteWise - Lite Demo",
        page_icon="✍️",
        layout="wide"
    )
    
    st.title("✍️ WriteWise - Lite Demo Version")
    st.write("*Testing UI - Full ML Models Installing...*")
    
    st.warning("""
    ⏳ **Installation in Progress**
    
    The full version with BERT and T5 models is being installed. This lite version lets you test the UI.
    Once installation completes, restart Streamlit for the full AI-powered analysis!
    """)
    
    st.markdown("---")
    
    with st.sidebar:
        st.header("📖 Status")
        st.info("""
        **Installation Status:**
        - ✅ Streamlit installed
        - ⏳ PyTorch installing...
        - ⏳ Transformers installing...
        - ⏳ TextStat installing...
        - ⏳ NLTK installing...
        
        **Time Remaining:** ~5-10 minutes
        
        Once complete, refresh this page!
        """)
    
    st.header("📝 Paste Your Essay")
    essay_text = st.text_area(
        "Enter your essay (demo mode - simulated analysis):",
        height=250,
        placeholder="Paste essay text here for demo analysis..."
    )
    
    if st.button("🔍 Analyze My Essay (Demo)", use_container_width=True, type="primary"):
        if essay_text:
            with st.spinner("Analyzing (demo mode)..."):
                time.sleep(1)
                result = demo_analyze(essay_text)
            
            if "error" in result:
                st.error(result["error"])
            else:
                # Display score
                col1, col2, col3 = st.columns([1, 2, 2])
                with col1:
                    st.metric("Score", f"{result['overall_score']}/100")
                    st.metric("Grade", result['grade'])
                
                with col2:
                    st.success(result['message'])
                    st.info(f"💡 {result['recommendation']}")
                
                if result['overall_score'] >= 90:
                    st.balloons()
                
                # Tabs
                tab1, tab2, tab3, tab4, tab5 = st.tabs([
                    "📖 Structure", "🔤 Grammar", "📊 Readability", "🎯 Vocabulary", "✨ Improvements"
                ])
                
                with tab1:
                    st.subheader("Structure")
                    col1, col2, col3, col4 = st.columns(4)
                    struct = result['structure']
                    col1.metric("Paragraphs", struct['paragraph_count'])
                    col2.metric("Sentences", struct['sentence_count'])
                    col3.metric("Words", struct['word_count'])
                    col4.metric("Characters", struct['char_count'])
                
                with tab2:
                    st.subheader("Grammar & Style (Demo)")
                    gram = result['grammar']
                    st.metric("Acceptable", f"{gram['acceptable_percent']:.1f}%")
                    if gram['issues']:
                        st.markdown("**Sample Issues:**")
                        for issue in gram['issues'][:3]:
                            st.write(f"- {issue['sentence'][:100]}...")
                
                with tab3:
                    st.subheader("Readability (Demo)")
                    read = result['readability']
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Flesch", f"{read['flesch_ease']:.1f}")
                    col2.metric("Grade", read['text_standard'])
                    col3.metric("Gunning Fog", f"{read['gunning_fog']:.1f}")
                
                with tab4:
                    st.subheader("Vocabulary")
                    vocab = result['vocabulary']
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Unique Words", vocab['unique_words'])
                    col2.metric("Total Words", vocab['total_words'])
                    col3.metric("Unique %", f"{vocab['unique_ratio']:.1f}%")
                
                with tab5:
                    st.subheader("Improvements (Demo)")
                    st.text_area("Suggested", value=result['improved_text'], height=200, disabled=True)
        else:
            st.warning("Please paste your essay first!")

if __name__ == "__main__":
    main()
