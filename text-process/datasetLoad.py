import nltk
import pandas as pd
import re
from nltk.corpus import stopwords

def clean_tweet(text):
    text = re.sub(r'http\S+', '', text)     
    text = re.sub(r'@\w+', '', text)         
    text = re.sub(r'#', '', text)            
    text = re.sub(r'[^A-Za-z\s]', '', text) 
    text = text.lower().strip()             
    return text

def dataLoad():
    df = pd.read_csv(
        "training.1600000.processed.noemoticon.csv",
        encoding='latin-1',
        header=None,
        nrows=1000  
    )
    df.columns = ['target', 'ids', 'date', 'flag', 'user', 'text']
    df['target'] = df['target'].replace({0: 'negative', 4: 'positive'})
    
    df['clean_text'] = df['text'].apply(clean_tweet)

    stop_words = set(stopwords.words('english'))
    df['clean_text'] = df['clean_text'].apply(
        lambda x: ' '.join([word for word in nltk.word_tokenize(x) if word not in stop_words])
    )

    return df.head(1000)
