# a = 'e'
# if a in ['a', 'e', 'i', 'o', 'u', 'y']:
#     print("c'est une voyelle")
# else:
#     print("ce n'est pas une voyelle")

# ex1 fonction qui verifie si une lettre est une voyelle
def est_voyelle(lettre):
    if lettre in ['a', 'e', 'i', 'o', 'u', 'y']:
        print("c'est une voyelle")
        return True
    else:
        print("ce n'est pas une voyelle")
        return False

lettre = input("ecrivez une lettre : ")
# est_voyelle(lettre)

# ex2 fonction qui verifie si une annee est bissextile ou pas
def calcul_annee_bissextile(annee):
    return annee % 400 == 0 or annee % 4 == 0 and annee % 100 != 0

def est_voyelle(lettre):
    return lettre in ['a', 'e', 'i', 'o', 'u', 'y']

# ex3 fonction qui renvoie le nombre de voyelles dans une chaine de caracteres

def nb_voyelles(texte):
    texte = int(texte)
    if type(texte) == str:
        compteur = 0
        for lettre in texte:
            if est_voyelle(lettre):
                compteur += 1
        return compteur
    else:
        print("input incorrect")
        return -1


# print(nb_voyelles("15"))

# ex4 fonction qui renvoie la table de multiplication de 1 a 10 'range'

def table_multiplication():
    for n in range(1, 11):
        for i in range(1, 11):
            print(f"{n*i:4}", end=" |")
        print()

def table_multiplication2(a, b):
    for n in range(1, a+1):
        for i in range(1, b+1):
            print(f"{n*i:4}", end=" |")
        print()
print(table_multiplication2(4, 4))

# ex5 fonction qui donne la liste de mots dans le texte.
import re
import string

def compter_mots(texte):
    return re.sub(f"[{[x for x in string.punctuation  if x not in "-'"]}]", " ", texte).split()
    # autres versions du return qui marchent aussi
    # return re.sub(r"[!\"#$%&'()*+,-./{|}~]", " ", texte).split()
    # return re.findall(r"\b[a-zA-ZÀ-ÿ][a-zA-ZÀ-ÿ0-9'-]*\b", texte)

def listWords(str:str, d:int=5):
    if not str : return -1
    str+=' '
    liste=[]
    tmpStr=""
    for letter in str:
        if letter != ' ' and letter != ',' and letter != '.':
            tmpStr+=letter
        else: 
            if tmpStr != "":
                liste.append(tmpStr.strip())
                tmpStr=""
            
    return liste

# myListWords = listWords("salut    ,   bien merci")
# print(myListWords)
# print(compter_mots("fqe, fqegq,fqe-fqe  fqegq; \nyrsyhs         a"))
