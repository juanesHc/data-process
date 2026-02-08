import matplotlib.pyplot as plt
import seaborn as sns

def plot_sentiment_distribution(df):
    sentiment_counts = df['sentiment'].value_counts(normalize=True) * 100
    plt.figure(figsize=(6,4))
    sns.barplot(x=sentiment_counts.index, y=sentiment_counts.values)
    plt.title('Distribución de Sentimientos (%)')
    plt.xlabel('Sentimiento')
    plt.ylabel('Porcentaje')
    plt.savefig('sentiment_distribution.png')
