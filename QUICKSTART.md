# WriteWise - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
cd d:\ai\Essay_Feedback_Tool
pip install -r requirements.txt
```

⏱️ **First time:** 3-5 minutes (installs packages and downloads AI models ~2GB)
⏱️ **Next time:** 30 seconds

### Step 2: Run the Application
```bash
streamlit run feedback_tool.py
```

✅ App opens automatically at `http://localhost:8501`

### Step 3: Use WriteWise
1. **Paste your essay** in the text area
2. **Click "Analyze My Essay"** button
3. **Review detailed feedback** in the tabs
4. **Download your report** if needed

---

## 📋 System Requirements

- **Python:** 3.9 or higher
- **RAM:** 4GB minimum (8GB+ recommended)
- **Disk Space:** 3GB free (for model downloads)
- **Internet:** Required for first run only

---

## ⚡ What You Get

### Instant Analysis Of:
- ✅ Grammar & Style Issues
- 📖 Readability Score & Grade Level
- 🎯 Vocabulary Complexity
- 🧾 Paragraph & Sentence Structure
- ✨ AI-Suggested Improvements
- 🏆 Overall Grade (A-F)

### Output Features:
- 📊 Visual metrics dashboard
- 📥 Downloadable text report
- 📈 Session history tracking
- 💡 Actionable recommendations

---

## 🎯 Example Workflow

**Input:**
```
"Education are important because it help us learn. Teachers learns us 
many things. Everyone should go to school and study very hard."
```

**Output:**
```
Overall Score: 52/100 [Grade D]
Status: Fair writing. Your essay has potential but needs improvement.

Structure: 1 paragraph, 3 sentences, 32 words

Readability: 82.5 (Very Easy - 5th Grade)

Grammar Issues Found: 2
  ⚠️ "Education are important..." - Grammatically unacceptable
  ⚠️ "Teachers learns us..." - Grammatically unacceptable

Vocabulary: 25 unique words / 32 total (78.1% unique)

AI Suggestion:
"Education is important because it helps us learn. Teachers teach us 
many things. Everyone should attend school and study diligently."
```

---

## 🆘 Troubleshooting

### "Models failed to load"
```bash
# Check internet connection and retry
streamlit run feedback_tool.py
```

### "No module named 'streamlit'"
```bash
pip install -r requirements.txt
```

### "Port 8501 already in use"
```bash
streamlit run feedback_tool.py --server.port 8502
```

### "Out of memory" error
- Close other applications
- Reduce essay length
- Use GPU mode if available
- Or use smaller models (edit feedback_tool.py)

---

## 📁 Project Files

```
Essay_Feedback_Tool/
├── feedback_tool.py              ← Main app (run this!)
├── requirements.txt              ← Dependencies
├── README.md                     ← Full documentation
├── QUICKSTART.md                 ← This file
├── check_installation.py         ← Verify setup
│
└── utils/
    ├── text_preprocessing.py     ← Text utilities
    ├── readability_metrics.py    ← Readability scoring
    ├── result_formatter.py       ← Output formatting
    └── __init__.py               ← Package init
```

---

## 🎓 Learning Resources

The project demonstrates:
- **NLP:** BERT for classification, T5 for generation
- **Python:** OOP, functional programming, file I/O
- **Streamlit:** Interactive UI, caching, state management
- **ML:** Model loading, inference, preprocessing

Perfect for learning modern NLP applications!

---

## 💡 Tips for Best Results

1. **Minimum essay:** 50 characters
2. **Optimal length:** 300-2000 words
3. **Best results:** Well-structured essays with complete thoughts
4. **Time:** First analysis ~2 min, subsequent ones ~30-60 sec

---

## 🚀 Next Steps

- ✅ Run the app
- ✅ Analyze a sample essay
- ✅ Try different essay types
- ✅ Download and review reports
- ✅ Check the full README.md for advanced features

---

**Questions?** Check `README.md` for detailed documentation!

**Let's improve your writing!** ✨
