"""
WriteWise: AI-Powered Essay & Assignment Feedback Tool
Uses BERT for grammar analysis, T5 for suggestions, and TextStat for readability.
"""

import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import streamlit as st
from transformers import pipeline
import nltk

# Import utility modules
from utils.text_preprocessing import (
    split_sentences, split_paragraphs, extract_words, 
    validate_text, get_text_stats
)
from utils.readability_metrics import (
    calculate_readability_metrics, calculate_vocabulary_metrics,
    get_readability_interpretation
)
from utils.result_formatter import (
    calculate_overall_score, format_grammar_feedback, format_output,
    get_grade_feedback, export_feedback_as_text
)

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)


# ============================================================================
# MODEL LOADING & CACHING
# ============================================================================

@st.cache_resource
def load_bert_pipeline():
    """Load and cache BERT-CoLA model for grammar evaluation."""
    try:
        bert_pipeline = pipeline(
            "text-classification",
            model="textattack/bert-base-uncased-CoLA",
            tokenizer="textattack/bert-base-uncased-CoLA",
            device=-1  # Use CPU; set to 0 for GPU if available
        )
        return bert_pipeline
    except Exception as e:
        st.error(f"Error loading BERT model: {str(e)}")
        return None


@st.cache_resource
def load_t5_pipeline():
    """Load and cache T5 model for text improvement suggestions."""
    try:
        t5_pipeline = pipeline(
            "text2text-generation",
            model="t5-base",
            tokenizer="t5-base",
            device=-1  # Use CPU; set to 0 for GPU if available
        )
        return t5_pipeline
    except Exception as e:
        st.error(f"Error loading T5 model: {str(e)}")
        return None


# ============================================================================
# ANALYSIS FUNCTIONS
# ============================================================================

def analyze_grammar_and_style(bert_pipeline, text: str) -> tuple[list, float]:
    """
    Analyze grammar and style using BERT-CoLA model.
    
    Args:
        bert_pipeline: Loaded BERT pipeline
        text: Essay text to analyze
        
    Returns:
        Tuple of (grammar_results, grammar_score)
    """
    sentences = split_sentences(text)
    results = []
    acceptable_count = 0
    
    if not sentences:
        return [], 0
    
    for sent in sentences:
        if len(sent.strip()) < 3:
            continue
        
        try:
            prediction = bert_pipeline(sent[:512], truncation=True)[0]
            label = prediction.get("label", "LABEL_0")
            score = float(prediction.get("score", 0.0))
            
            # LABEL_1 = grammatically acceptable, LABEL_0 = unacceptable
            is_acceptable = "LABEL_1" in label or (score > 0.5 and "LABEL_0" not in label)
            
            if is_acceptable:
                acceptable_count += 1
            
            results.append({
                "sentence": sent,
                "label": label,
                "confidence": score,
                "good": is_acceptable
            })
        except Exception as e:
            results.append({
                "sentence": sent,
                "label": "ERROR",
                "confidence": 0,
                "good": False
            })
    
    grammar_score = (acceptable_count / len(results) * 100) if results else 0
    return results, grammar_score


def suggest_improvements(t5_pipeline, text: str) -> str:
    """
    Generate improved text suggestions using T5.
    
    Args:
        t5_pipeline: Loaded T5 pipeline
        text: Essay text to improve
        
    Returns:
        Improved/rephrased text
    """
    if not text or not text.strip():
        return text
    
    try:
        # Limit text length for T5 processing
        text_limited = text[:1000] if len(text) > 1000 else text
        prompt = f"paraphrase: {text_limited}"
        
        result = t5_pipeline(
            prompt,
            max_new_tokens=256,
            num_return_sequences=1,
            do_sample=False
        )
        
        improved = result[0]["generated_text"] if result else text
        return improved
    except Exception as e:
        st.warning(f"Could not generate improvements: {str(e)}")
        return text


def analyze_essay(bert_pipeline, t5_pipeline, text: str) -> dict:
    """
    Perform complete essay analysis.
    
    Args:
        bert_pipeline: BERT model pipeline
        t5_pipeline: T5 model pipeline
        text: Essay text to analyze
        
    Returns:
        Dictionary with complete analysis results
    """
    # Validate input
    is_valid, validation_msg = validate_text(text)
    if not is_valid:
        return {"error": validation_msg}
    
    # Get basic statistics
    text_stats = get_text_stats(text)
    words = extract_words(text)
    
    # Analyze grammar
    grammar_results, grammar_score = analyze_grammar_and_style(bert_pipeline, text)
    grammar_feedback = format_grammar_feedback(grammar_results)
    
    # Calculate readability
    readability_metrics = calculate_readability_metrics(text)
    flesch_score = readability_metrics.get("flesch_ease", 0)
    readability_metrics["interpretation"] = get_readability_interpretation(flesch_score)
    
    # Calculate vocabulary metrics
    vocabulary_metrics = calculate_vocabulary_metrics(text, words)
    vocab_score = vocabulary_metrics.get("unique_ratio", 0)
    
    # Structure analysis
    structure = {
        "paragraph_count": text_stats.get("paragraph_count", 0),
        "sentence_count": text_stats.get("sentence_count", 0),
        "word_count": text_stats.get("word_count", 0),
        "char_count": text_stats.get("char_count", 0)
    }
    
    # Structure score based on balance
    structure_score = min(100, (text_stats.get("sentence_count", 1) / text_stats.get("paragraph_count", 1)) * 20)
    
    # Generate improvements
    improved_text = suggest_improvements(t5_pipeline, text)
    
    # Calculate overall score
    overall_score = calculate_overall_score(
        readability_score=flesch_score,
        grammar_score=grammar_score,
        vocab_score=vocab_score,
        structure_score=structure_score
    )
    
    # Format output
    output = format_output(
        grammar_feedback=grammar_feedback,
        readability=readability_metrics,
        vocabulary=vocabulary_metrics,
        structure=structure,
        improved_text=improved_text,
        overall_score=overall_score
    )
    
    return output


# ============================================================================
# STREAMLIT UI
# ============================================================================

def main():
    # Page configuration
    st.set_page_config(
        page_title="WriteWise - Essay Feedback Tool",
        page_icon="✍️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS
    st.markdown("""
        <style>
        .main { max-width: 1200px; margin: 0 auto; }
        .score-box { 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            font-size: 24px;
            font-weight: bold;
            margin: 10px 0;
        }
        .grade-a { background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); }
        .grade-b { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
        .grade-c { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
        .grade-d { background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); }
        .grade-f { background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); }
        </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.title("✍️ WriteWise - AI-Powered Essay & Assignment Feedback Tool")
    
    st.markdown("""
    WriteWise analyzes your essays using advanced AI models:
    - **BERT** for grammar and style evaluation
    - **T5** for generating improved text suggestions
    - **TextStat** for comprehensive readability analysis
    """)
    
    # Load models
    with st.spinner("Loading AI models... (first run may take a moment)"):
        bert_pipeline = load_bert_pipeline()
        t5_pipeline = load_t5_pipeline()
    
    if not bert_pipeline or not t5_pipeline:
        st.error("Failed to load AI models. Please check your internet connection and try again.")
        st.stop()
    
    # Sidebar with instructions
    with st.sidebar:
        st.header("📖 How to Use")
        st.markdown("""
        1. **Paste your essay** in the text area
        2. **Click "Analyze My Essay"** button
        3. **Review the feedback**:
           - Grammar and style issues
           - Readability metrics
           - Vocabulary analysis
           - Structure breakdown
           - AI-generated improvements
        4. **Download your report** if needed
        """)
        
        st.divider()
        st.subheader("📚 About WriteWise")
        st.info("""
        WriteWise combines three powerful NLP technologies:
        
        **BERT (textattack/bert-base-uncased-CoLA)**
        - Evaluates grammatical acceptability
        - Detects style issues at sentence level
        
        **T5-base**
        - Generates paraphrased/improved versions
        - Suggests alternative phrasings
        
        **TextStat**
        - Calculates Flesch Reading Ease
        - Provides grade level estimates
        - Measures readability complexity
        """)
        
        st.divider()
        st.markdown("**Version:** 1.0.0")
    
    # Main input area
    st.header("📝 Paste Your Essay")
    essay_text = st.text_area(
        "Enter your essay or assignment text here:",
        height=250,
        placeholder="Paste your essay content here and click 'Analyze My Essay' below..."
    )
    
    # Analysis button
    col1, col2, col3 = st.columns([1, 2, 2])
    with col1:
        analyze_button = st.button(
            "🔍 Analyze My Essay",
            use_container_width=True,
            type="primary"
        )
    
    # Process essay
    if analyze_button:
        with st.spinner("Analyzing your essay... This may take a moment."):
            analysis_result = analyze_essay(bert_pipeline, t5_pipeline, essay_text)
        
        if "error" in analysis_result:
            st.error(f"⚠️ {analysis_result['error']}")
        else:
            # Store in session history
            if "analysis_history" not in st.session_state:
                st.session_state.analysis_history = []
            
            st.session_state.analysis_history.append({
                "score": analysis_result["overall_score"],
                "grade": analysis_result["grade"]
            })
            
            # Display results
            display_analysis_results(analysis_result, essay_text)
    
    # Show past analyses
    if st.session_state.get("analysis_history"):
        st.divider()
        st.subheader("📊 Session History")
        col1, col2 = st.columns([1, 3])
        with col1:
            st.write(f"**Analyses:** {len(st.session_state.analysis_history)}")
        
        history_scores = [a["score"] for a in st.session_state.analysis_history]
        avg_score = sum(history_scores) / len(history_scores)
        with col2:
            st.write(f"**Average Score:** {avg_score:.1f}/100")


def display_analysis_results(analysis_result: dict, original_text: str):
    """Display comprehensive analysis results."""
    
    # Overall score and grade
    score = analysis_result["overall_score"]
    grade = analysis_result["grade"]
    emoji = analysis_result["emoji"]
    
    # Determine grade color
    grade_colors = {
        "A": "grade-a",
        "B": "grade-b",
        "C": "grade-c",
        "D": "grade-d",
        "F": "grade-f"
    }
    
    col1, col2, col3 = st.columns([1, 2, 2])
    with col1:
        st.markdown(f"""
        <div class="score-box {grade_colors.get(grade, '')}">
        {emoji}<br>
        {score}/100<br>
        <small>Grade {grade}</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.success(f"**{analysis_result['message']}**")
        st.info(f"💡 {analysis_result['recommendation']}")
    
    # Balloons for excellent grades
    if score >= 90:
        st.balloons()
    
    # Tabs for organized display
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📖 Structure", "🔤 Grammar", "📊 Readability", "🎯 Vocabulary", "✨ Improvements"
    ])
    
    with tab1:
        st.subheader("Essay Structure Analysis")
        structure = analysis_result.get("structure", {})
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("📄 Paragraphs", structure.get("paragraph_count", 0))
        col2.metric("📋 Sentences", structure.get("sentence_count", 0))
        col3.metric("📚 Words", structure.get("word_count", 0))
        col4.metric("🔤 Characters", structure.get("char_count", 0))
        
        # Structure feedback
        para_count = structure.get("paragraph_count", 1)
        sent_count = structure.get("sentence_count", 1)
        avg_sent_per_para = sent_count / para_count if para_count > 0 else 0
        
        st.markdown(f"""
        **Structure Insights:**
        - Average sentences per paragraph: {avg_sent_per_para:.1f}
        - Total content length: {structure.get('char_count', 0)} characters
        """)
    
    with tab2:
        st.subheader("Grammar & Style Feedback")
        grammar = analysis_result.get("grammar", {})
        
        acceptable = grammar.get("acceptable_percent", 0)
        issues = grammar.get("issues_count", 0)
        
        col1, col2 = st.columns(2)
        col1.metric("✅ Acceptable Sentences", f"{acceptable:.1f}%")
        col2.metric("⚠️ Issues Found", issues)
        
        if grammar.get("issues"):
            st.markdown("**Top Issues Detected:**")
            for i, issue in enumerate(grammar["issues"][:5], 1):
                with st.expander(f"Issue {i}: {issue['sentence'][:60]}..."):
                    st.write(f"**Full sentence:** {issue['sentence']}")
                    st.write(f"**Confidence:** {issue['confidence']:.2f}")
    
    with tab3:
        st.subheader("Readability Metrics")
        readability = analysis_result.get("readability", {})
        
        col1, col2, col3 = st.columns(3)
        col1.metric("📖 Flesch Reading Ease", f"{readability.get('flesch_ease', 0):.1f}")
        col2.metric("🎓 Grade Level", readability.get("text_standard", "N/A"))
        col3.metric("📊 Flesch-Kincaid Grade", f"{readability.get('flesch_grade', 0):.1f}")
        
        st.markdown(f"**Readability: {readability.get('interpretation', 'N/A')}**")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Gunning Fog Index", f"{readability.get('gunning_fog', 0):.1f}")
        with col2:
            st.metric("SMOG Index", f"{readability.get('smog_index', 0):.1f}")
    
    with tab4:
        st.subheader("Vocabulary Analysis")
        vocab = analysis_result.get("vocabulary", {})
        
        col1, col2, col3 = st.columns(3)
        col1.metric("🔤 Unique Words", vocab.get("unique_words", 0))
        col2.metric("📚 Total Words", vocab.get("total_words", 0))
        col3.metric("📈 Unique Ratio", f"{vocab.get('unique_ratio', 0):.1f}%")
        
        st.markdown(f"""
        **Vocabulary Insights:**
        - Type-Token Ratio: {vocab.get('type_token_ratio', 0):.3f}
        - Your vocabulary diversity is {'excellent' if vocab.get('unique_ratio', 0) > 60 else 'good' if vocab.get('unique_ratio', 0) > 50 else 'needs improvement'}.
        """)
    
    with tab5:
        st.subheader("AI-Generated Improvements")
        improved = analysis_result.get("improved_text", "")
        
        st.markdown("**Original Text:**")
        st.text_area("Original", value=original_text[:500], height=150, disabled=True)
        
        st.markdown("**AI Suggested Improvement:**")
        st.text_area("Improved", value=improved, height=150, disabled=True)
    
    # Download report
    st.divider()
    st.subheader("📥 Download Your Report")
    
    report_text = export_feedback_as_text(analysis_result, original_text)
    
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📄 Download as Text",
            data=report_text,
            file_name="writewise_feedback.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    with col2:
        st.info("💡 Save your report for future reference or to track improvements!")


if __name__ == "__main__":
    main()
