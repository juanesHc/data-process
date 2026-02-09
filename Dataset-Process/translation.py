from deep_translator import GoogleTranslator
import pandas as pd

def translateDataSet(dataSet):
    dataSet["country_english"] = dataSet["country"].apply(lambda x: GoogleTranslator(source='auto', target='en').translate(x))
    dataSet.to_csv("data/mergedCountriesEnglish.csv", index=False)
    print("Traducción completa")
    return dataSet