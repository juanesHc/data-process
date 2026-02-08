from wordcloud import WordCloud
import matplotlib.pyplot as plt

def generate_wordclouds(df):
    sentiments = ['positive', 'neutral', 'negative']
    
    for sentiment in sentiments:
        text = ' '.join(df[df['sentiment'] == sentiment]['clean_text'])
        
        if not text.strip():
            print(f"No hay texto para el sentimiento '{sentiment}'.")
            continue
        
        wordcloud = WordCloud(
            width=800,
            height=400,
            background_color='white',
            max_words=150,
            colormap='viridis' if sentiment == 'positive' else 
                      'cool' if sentiment == 'neutral' else 'autumn'
        ).generate(text)
        
        plt.figure(figsize=(8, 5))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title(f'Nube de palabras - {sentiment.capitalize()}')
        plt.savefig(f'wordcloud_{sentiment}.png')