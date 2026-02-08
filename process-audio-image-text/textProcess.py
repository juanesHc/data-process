import os
from tkinter import Tk, filedialog
import nltk
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import re
from nltk.corpus import stopwords
from collections import Counter
from textblob import TextBlob
from nltk.tokenize import sent_tokenize, word_tokenize

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

def selectText():
    root = Tk()
    root.withdraw()  
    filePath = filedialog.askopenfilename(
        title="Selecciona un archivo de audio",
        filetypes=[("Archivos de text", "*.doc *.txt *.pdf")]
    )
    return filePath
def loadText(filePath):
    if not filePath:
        raise ValueError("No se seleccionó ningún archivo de audio.")
    
    with open(filePath, 'r', encoding='utf-8') as file:
        text = file.read()
    print(text)
    return text

def cleanText(text):
    text = text.lower()
    text = re.sub(r"[^\w\sáéíóúñü]", "", text)
    print("Cleaned Text:")
    print(text)
    return text

def generateWordFrecuency(text,savePath):
    os.makedirs(os.path.dirname(savePath), exist_ok=True)

    most_common = getMostCommonWords(text,5)

    if not most_common:
        print("⚠️ No valid words found in text.")
        return

    # Separate words and counts for plotting
    words, counts = zip(*most_common)

    # Create frequency diagram
    plt.figure(figsize=(10, 5))
    plt.bar(words, counts, color="skyblue")
    plt.title(f"Top {5} Most Frequent Words")
    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig(savePath)
    plt.close()

def generateWordCloud(text,savePath):
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)

    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(savePath)
    plt.close()

def getBasicStats(text):
    sentences = sent_tokenize(text)
    words = word_tokenize(text)
    avg_word_len = sum(len(w) for w in words) / len(words)
    return {
        "sentences": len(sentences),
        "words": len(words),
        "avg_word_length": round(avg_word_len, 2),
    }

def getMostCommonWords(text, n=10):
    words = text.split()
    stop_words = set(stopwords.words("english"))
    words = [w for w in words if w not in stop_words]
    freq = Counter(words)
    return freq.most_common(n)

def getSentimentFromText(text):
    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity

    if sentiment_score > 0.2:
        sentiment_label = "Positive"
    elif sentiment_score < -0.2:
        sentiment_label = "Negative"
    else:
        sentiment_label = "Neutral"

    return {
        "polarity": round(sentiment_score, 3),
        "label": sentiment_label
    }

def textAnalysis():
    print("Text Analysis")

    textPath = selectText()
    text = loadText(textPath)
    cleaned = cleanText(text)

  
    generateWordFrecuency(cleaned,"results/text/wordfrequency.png")
    generateWordCloud(cleaned,"results/text/wordcloud.png")

    stats = getBasicStats(text)
    common_words = getMostCommonWords(text)
    sentiment = getSentimentFromText(text)


    print("Basic Statistics:")
    for key, val in stats.items():
        print(f" - {key}: {val}")

    print("Most Common Words:")
    for word, count in common_words:
        print(f" - {word}: {count}")

    print("Sentiment Analysis:")
    print(f" - Polarity: {sentiment['polarity']}")
    print(f" - Sentiment: {sentiment['label']}")

    print("Word cloud saved to 'results/text/wordcloud.png'")