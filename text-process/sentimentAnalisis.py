from nltk.sentiment import SentimentIntensityAnalyzer
import nltk


def sentiment_analysis(df):
    sia = SentimentIntensityAnalyzer()

    df['clean_text'] = df['clean_text'].fillna('')

    def get_sentiment(text):
        if isinstance(text, str) and text.strip() != '':
            return sia.polarity_scores(text)['compound']
        else:
            return 0 

    df['sentiment_score'] = df['clean_text'].apply(get_sentiment)

    df['sentiment'] = df['sentiment_score'].apply(
        lambda s: 'positive' if s > 0.05 else ('negative' if s < -0.05 else 'neutral')
    )

    print(df[['clean_text', 'sentiment_score', 'sentiment']].head(10))
    return df