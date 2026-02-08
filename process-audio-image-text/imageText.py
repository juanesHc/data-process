import cv2
import pytesseract
from PIL import Image
import os

from imageProcess import loadImage, selectImage
from textProcess import cleanText, generateWordCloud, generateWordFrecuency, getBasicStats, getMostCommonWords, getSentimentFromText

def extractTextFromImage(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

    temp_path = "temp_ocr_image.png"
    cv2.imwrite(temp_path, gray)

    text = pytesseract.image_to_string(Image.open(temp_path), lang='eng')

    os.remove(temp_path)

    return text

def imageTextAnalysis():
    print(" Image-Text Analysis")
    imagePath = selectImage()
    image = loadImage(imagePath)

    extracted_text = extractTextFromImage(image)
    print("Extracted Text:")
    print(extracted_text)
    cleaned = cleanText(extracted_text)

  
    generateWordFrecuency(cleaned,"results/image-text/wordfrequency.png")
    generateWordCloud(cleaned,"results/image-text/wordcloud.png")

    stats = getBasicStats(cleaned)
    common_words = getMostCommonWords(cleaned)
    sentiment = getSentimentFromText(cleaned)

    print("Basic Statistics:")
    for key, val in stats.items():
        print(f" - {key}: {val}")

    print("Most Common Words:")
    for word, count in common_words:
        print(f" - {word}: {count}")

    print("Sentiment Analysis:")
    print(f" - Polarity: {sentiment['polarity']}")
    print(f" - Sentiment: {sentiment['label']}")


    generateWordCloud(extracted_text, savePath="results/image-text/wordcloud.png")
