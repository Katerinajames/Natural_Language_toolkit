import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Κατέβασε τα δεδομένα την πρώτη φορά
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

sentence = " This is an example of a sentence tokenization  "
tokens = word_tokenize(sentence)
tagged = pos_tag(tokens)
print(tagged)



