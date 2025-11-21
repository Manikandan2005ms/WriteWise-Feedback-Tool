# WriteWise: AI-Powered Essay & Assignment Feedback Tool

## 📋 Abstract

WriteWise is a sophisticated web-based application that leverages state-of-the-art Natural Language Processing (NLP) models to provide comprehensive feedback on essays and written assignments. By combining BERT (Bidirectional Encoder Representations from Transformers) for grammar and style analysis, T5 (Text-to-Text Transfer Transformer) for generating improved text suggestions, and TextStat for readability metrics, WriteWise delivers detailed, actionable feedback to help students and writers improve their work.

---

## 🎯 Objective

The primary objective of WriteWise is to:

1. **Analyze Grammar & Style** - Use BERT to evaluate sentence-level grammatical acceptability and identify style issues
2. **Generate Improvement Suggestions** - Leverage T5 to paraphrase and suggest improved versions of text
3. **Measure Readability** - Calculate Flesch Reading Ease, grade levels, and other readability metrics
4. **Assess Vocabulary Complexity** - Compute unique word ratio and vocabulary richness
5. **Evaluate Structure** - Analyze paragraph and sentence distribution
6. **Assign Overall Score** - Generate a composite score (0-100) based on all metrics
7. **Provide Actionable Feedback** - Deliver clear, constructive recommendations for improvement

---

## 🧬 AI Models Used

### 1. **BERT-CoLA** (Grammar & Style Analysis)
- **Model:** `textattack/bert-base-uncased-CoLA`
- **Purpose:** Evaluates grammatical acceptability at the sentence level
- **Output:** Classification label (acceptable/unacceptable) with confidence scores
- **Application:** Identifies grammatically problematic sentences and flags style issues

### 2. **T5-Base** (Text Improvement)
- **Model:** `t5-base`
- **Purpose:** Generates paraphrased and improved versions of input text
- **Output:** Rephrased text with alternative formulations
- **Application:** Suggests better ways to express ideas with improved clarity and flow

### 3. **TextStat** (Readability Metrics)
- **Metrics Calculated:**
  - Flesch Reading Ease (0-100 scale)
  - Flesch-Kincaid Grade Level
  - Gunning Fog Index
  - SMOG Index
  - Automated Readability Index (ARI)
  - Dale-Chall Readability Score
  - Linsear Write Formula
- **Purpose:** Provides comprehensive readability analysis
- **Output:** Multiple readability scores and grade-level estimates

---

## 🔄 Workflow Diagram

```
┌─────────────────────────────────────┐
│   User Pastes Essay Text             │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   Input Validation & Preprocessing  │
│   - Text cleaning                    │
│   - Sentence segmentation            │
│   - Word extraction                  │
└──────────────┬──────────────────────┘
               │
        ┌──────┴───────┬─────────────┬──────────────┐
        │              │             │              │
        ▼              ▼             ▼              ▼
    ┌────────┐    ┌────────┐   ┌────────┐    ┌────────┐
    │  BERT  │    │   T5   │   │TextStat│    │Structure
    │Grammar │    │Improve │   │Metrics │    │Analysis
    │Analysis│    │Text    │   │        │    │        
    └────────┘    └────────┘   └────────┘    └────────┘
        │              │             │              │
        └──────┬───────┴─────────────┴──────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   Calculate Overall Score            │
│   Weighted Combination:              │
│   - Readability (35%)                │
│   - Grammar (35%)                    │
│   - Vocabulary (20%)                 │
│   - Structure (10%)                  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   Format Results & Generate Report   │
│   - Grade assignment (A-F)           │
│   - Feedback messages                │
│   - Detailed metrics breakdown       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   Display in Streamlit UI             │
│   - Metrics dashboard                 │
│   - Detailed analysis tabs            │
│   - Download report option            │
└─────────────────────────────────────┘
```

---

## 📁 Project Structure

```
Essay_Feedback_Tool/
│
├── feedback_tool.py              # Main Streamlit application
├── requirements.txt              # Python dependencies
│
├── utils/
│   ├── text_preprocessing.py     # Text processing utilities
│   ├── readability_metrics.py    # Readability calculation functions
│   └── result_formatter.py       # Output formatting and scoring
│
└── README.md                     # This file
```

---

## 🛠️ Technical Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Framework** | Streamlit | ≥1.28.0 |
| **NLP Models** | Transformers (HuggingFace) | ≥4.35.0 |
| **Deep Learning** | PyTorch | ≥2.0.0 |
| **Readability** | TextStat | ≥0.7.2 |
| **NLP Tools** | NLTK | ≥3.8.1 |
| **Data Processing** | Pandas | ≥2.0.0 |
| **Numerical** | NumPy | ≥1.24.0 |
| **Language** | Python | ≥3.9 |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- ~3GB disk space (for model downloads)
- Internet connection (for downloading models)

### Step 1: Clone or Create Project Folder
```bash
cd d:\ai
# Project folder is: Essay_Feedback_Tool
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# On Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1

# Or on Windows Command Prompt
python -m venv venv
venv\Scripts\activate.bat
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

The first installation will download the BERT and T5 models (~2GB), which may take several minutes.

### Step 4: Run the Application
```bash
streamlit run feedback_tool.py
```

The application will open in your default browser at `http://localhost:8501`

---

## 📖 Usage Guide

### Basic Workflow

1. **Launch the App**
   ```bash
   streamlit run feedback_tool.py
   ```

2. **Paste Your Essay**
   - Click the text area
   - Paste your essay or assignment text
   - Minimum 50 characters required

3. **Click "Analyze My Essay"**
   - Wait for analysis to complete (first run: ~2 minutes)
   - Subsequent analyses are faster

4. **Review Detailed Feedback**
   - **Structure Tab:** Paragraph, sentence, and word counts
   - **Grammar Tab:** Grammar issues and acceptability percentage
   - **Readability Tab:** Flesch score, grade levels, complexity metrics
   - **Vocabulary Tab:** Unique words, word diversity, type-token ratio
   - **Improvements Tab:** AI-suggested rephrasing

5. **Download Your Report**
   - Click "Download as Text" button
   - Save the detailed feedback report for future reference

---

## 📊 Output Explanation

### Overall Score (0-100)

The overall score is a weighted combination of four metrics:

- **Readability (35%)** - Based on Flesch Reading Ease
- **Grammar (35%)** - Percentage of grammatically acceptable sentences
- **Vocabulary (20%)** - Unique word ratio
- **Structure (10%)** - Balance between paragraphs and sentences

### Grading Scale

| Score | Grade | Feedback | Color |
|-------|-------|----------|-------|
| 90-100 | A | Excellent writing! | Green |
| 80-89 | B | Very good writing | Blue |
| 70-79 | C | Good writing | Pink |
| 60-69 | D | Fair writing | Orange |
| 0-59 | F | Needs improvement | Red |

### Key Metrics

**Flesch Reading Ease (0-100)**
- 90-100: Very Easy (5th grade)
- 80-89: Easy (6th grade)
- 70-79: Fairly Easy (7th grade)
- 60-69: Standard (8th-9th grade)
- 50-59: Fairly Difficult (10th-12th grade)
- 30-49: Difficult (College)
- 0-29: Very Difficult (Graduate)

**Grammar Acceptability**
- ✅ Acceptable sentences (grammatically correct)
- ⚠️ Problem sentences (needs improvement)

---

## 🎨 User Interface

### Main Dashboard
```
┌─────────────────────────────────────────────────────────────┐
│ ✍️ WriteWise - Essay Feedback Tool                          │
│ AI-Powered Essay & Assignment Feedback Tool                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ 📝 Paste Your Essay                                        │
│ ┌─────────────────────────────────────────────────────────┐│
│ │                                                         ││
│ │  [Text area for essay input]                          ││
│ │                                                         ││
│ └─────────────────────────────────────────────────────────┘│
│                                                             │
│  [🔍 Analyze My Essay]                                    │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ Results (after analysis):                                  │
│                                                             │
│ ┌──────────┐  ┌──────────────────────────────────────────┐ │
│ │ 82/100  │  │ Very good writing!                      │ │
│ │ Grade B │  │ 💡 Make a few minor adjustments...      │ │
│ └──────────┘  └──────────────────────────────────────────┘ │
│                                                             │
│ [📖 Structure] [🔤 Grammar] [📊 Readability] ...          │
│                                                             │
│ Detailed metrics, issues, and improvements...             │
│                                                             │
│ [📄 Download as Text]                                     │
└─────────────────────────────────────────────────────────────┘
```

### Sidebar
- Instructions on how to use the tool
- About WriteWise section
- AI models information
- Version information

---

## ⚙️ Configuration

### Device Selection (GPU/CPU)
Edit `feedback_tool.py` to use GPU if available:

```python
# Line in load_bert_pipeline():
device=0  # Use GPU (set to -1 for CPU)

# Line in load_t5_pipeline():
device=0  # Use GPU (set to -1 for CPU)
```

### Model Selection
To use different BERT or T5 models, edit the model names:

```python
# In load_bert_pipeline()
model="textattack/bert-base-uncased-CoLA"  # Change this

# In load_t5_pipeline()
model="t5-base"  # Change to "t5-small" for faster, less accurate results
```

---

## 📈 Performance Notes

### First Run
- **Time:** 2-3 minutes
- **Downloads:** BERT model (~350MB) + T5 model (~900MB)
- **Memory:** 4GB minimum recommended

### Subsequent Runs
- **Time:** 30-60 seconds per essay
- **Models:** Cached in Streamlit memory
- **No re-downloads:** Once cached, models load instantly

### Optimization Tips
1. Use GPU if available (significantly faster)
2. Use smaller models for faster analysis:
   - `distilbert-base-uncased` instead of BERT
   - `t5-small` instead of `t5-base`
3. Limit essay length to <2000 words for fastest results

---

## 🧪 Testing the Application

### Sample Test Essays

**Test 1: Grammatically Correct Essay**
```
The importance of education cannot be overstated. Throughout history, 
education has been the cornerstone of societal progress. It empowers 
individuals with knowledge and skills necessary for success.
```
Expected: Grade A, 85-95/100

**Test 2: Essay with Grammar Issues**
```
Education are important. The students learns alot from school. They 
should studies hard for doing good in exams. Everyone should goes 
to school.
```
Expected: Grade D or F, 40-60/100

---

## 🚧 Troubleshooting

### Issue: "Models failed to load"
**Solution:** Check internet connection and ensure sufficient disk space

### Issue: App is very slow
**Solution:** 
- Check system RAM (minimum 4GB)
- Consider using `t5-small` instead of `t5-base`
- Run on GPU if available

### Issue: NLTK tokenizer not found
**Solution:** Already handled - app auto-downloads `punkt` tokenizer on first run

### Issue: Port 8501 already in use
**Solution:** Run on different port:
```bash
streamlit run feedback_tool.py --server.port 8502
```

---

## 📊 Results & Conclusion

WriteWise successfully combines three powerful NLP technologies:

### What It Achieves
✅ Sentence-level grammar evaluation using BERT  
✅ AI-powered text improvement suggestions via T5  
✅ Comprehensive readability scoring with 8+ metrics  
✅ Vocabulary complexity analysis  
✅ Structural assessment and recommendations  
✅ Unified score (0-100) for easy interpretation  
✅ Beautiful, intuitive user interface  
✅ Session history tracking  
✅ Downloadable feedback reports  

### Key Features
- **Accurate Grammar Detection:** BERT-CoLA identifies grammatically unacceptable sentences
- **Intelligent Paraphrasing:** T5 generates readable alternative phrasings
- **Multi-metric Readability:** 8 different readability formulas for comprehensive analysis
- **User-Friendly:** No technical knowledge required
- **Fast Processing:** Cached models for near-instant feedback on subsequent analyses
- **Actionable Feedback:** Clear grades, scores, and recommendations

### Limitations
- Grammar analysis is sentence-level; context understanding is limited
- T5 improvement suggestions may not always be better, just different
- Very short essays (<50 chars) cannot be analyzed
- Performance depends on system RAM and CPU/GPU availability

### Future Enhancements
- PDF report export
- Plagiarism detection integration
- Real-time suggestions as user types
- Multi-language support
- Custom analysis presets (academic, business, creative writing)
- Comparison with previous versions
- Teacher dashboard for batch analysis

---

## 📝 License & Attribution

**WriteWise** uses open-source models from Hugging Face:
- BERT model: textattack/bert-base-uncased-CoLA
- T5 model: t5-base
- Framework: Streamlit (open source)

This project is educational and intended for students and educators.

---

## 👨‍💻 Author & Support

**Project:** WriteWise v1.0.0  
**Created:** November 2025  
**Technology:** Python, Streamlit, Transformers, TextStat

For issues or suggestions, refer to the application's sidebar for model information.

---

## 🎓 Educational Value

WriteWise is designed to help:
- **Students** understand their writing strengths and weaknesses
- **Teachers** provide detailed feedback at scale
- **Non-native speakers** improve English writing
- **Content creators** enhance readability and engagement
- **Researchers** analyze text quality automatically

---

**Happy writing! Use WriteWise to improve your essays and assignments.** ✨
"# WriteWise-Feedback-Tool" 
