
import nltk

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

def pos_tagging(text):
    
   
    words = nltk.word_tokenize(text)
   
    pos_tags = nltk.pos_tag(words)
    
    
    return pos_tags



example_text = "Students are preparing for their final examinations diligently."


result = pos_tagging(example_text)


print("Input Sentence:", example_text)
print("\nPOS Tagging Result:\n")

for word, tag in result:
    print(word, ":", tag)