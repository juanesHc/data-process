from datasetLoad import dataLoad 
from sentimentAnalisis import sentiment_analysis
from stadistics import plot_sentiment_distribution
from generateWorldCloud import generate_wordclouds


if __name__ == "__main__":
    df = dataLoad()
    df = sentiment_analysis(df)
    plot_sentiment_distribution(df)
    generate_wordclouds(df)


