import nltk
nltk.download('punkt')
nltk.download('punkt_tab')

from nltk.tokenize import sent_tokenize


def segment_text(text):
    sentences = sent_tokenize(text)
    return sentences[:5]