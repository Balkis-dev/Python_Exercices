
# fonction qui donne la liste  de mots dans un texte
# def list_mots(phrase):
#     return phrase.split()
   
# phrase = "bonjour je m'appelle balkis omer"
# print (list_mots(phrase))


import re
import string

print(string.punctuation)

def compter_mots(texte):
    
    return re.sub(r"[!#$%&'()*+,-./:;<=>?@[\]^_`{|}~]" ," " , texte).split()
  #  return re.findall(r"[a-zA-ZA-Y][a-zA-ZA-Y0-9'-]*\b" , texte)
print("hi  ,from the secound fonction")


def listWords(str:str , d:int=5):
    if not str : re -1
    srt+=' '
    liste=[]
    tmpStr=""
    for lettre in str :
        if lettre != ' ' and lettre !=',' and lettre !='.':
            tmpStr+=lettre
        else:
            if tmpStr !="":
                liste.append(tmpStr.strip())
                tmpStr=""
    return liste    











