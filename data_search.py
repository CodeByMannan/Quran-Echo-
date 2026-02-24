import json 
import unicodedata
import difflib


with open("quran.json" , "r") as f:
    quran = json.load(f)



def normalize_arabic(text):

    text = unicodedata.normalize('NFD', text)
    text = ''.join(
        c for c in text
        if not unicodedata.combining(c)
    )
    text = text.replace('ٱ', 'ا')
    return text

def search(text , quran_data):
    best_match = None
    highest_ratio = 0
    text = normalize_arabic(text)
    for aayah in quran_data:
        erab_removed = normalize_arabic(aayah["content"])
        ratio = difflib.SequenceMatcher(None , text.strip() , erab_removed.strip()).ratio()
        if ratio > highest_ratio:
            highest_ratio = ratio 
            best_match = aayah
        if highest_ratio > 0.8:
            return best_match["surah_number"] , best_match["verse_number"] , best_match["content"]
      
    return None 
  
query ="الحمد لله رب العالمين"
result = (search(query , quran))   





if result:
    print(f"Surah ({result[0]})")
    print(f"Aaha : {result[1]} ...({result[2]})")
else:
    print("No found ")    
    
    