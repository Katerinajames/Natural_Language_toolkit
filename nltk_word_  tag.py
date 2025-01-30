import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag
sentence = " This is an example of a sentence tokenization  "
tokens = nltk.word_tokenize(sentence)
tagged = pos_tag(tokens)
print(tagged )



