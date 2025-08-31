import re
from collections import Counter
from langdetect import detect
import textstat

def analyze_text(text):
    tokens = re.findall(r'\b\w+\b', text)
    stopwords = {
        'the', 'is', 'and', 'in', 'to', 'of', 'for', 'on',
        'with', 'as', 'at', 'by', 'from', 'this', 'that',
        'an', 'or', 'a', 'be'
    }
    keywords = [t.lower() for t in tokens if t.lower() not in stopwords and len(t) > 2]
    freq = Counter(keywords).most_common(3)
    named = list(set([w for w in tokens if w.istitle()]))[:3]

    return {
        "Top_Words": [f[0] for f in freq],
        "Named_Entities": named,
        "Word_Count": len(tokens),
        "Char_Count": len(text),
        "Keyword_Density": round(len(keywords)/len(tokens), 2) if tokens else 0,
        "Language": detect(text) if text.strip() else "undetected",
        "Readability_Score": textstat.flesch_reading_ease(text),
        "Reading_Level": textstat.text_standard(text, float_output=False)
    }
