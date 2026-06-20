
# function qui verifie si une annee est bissextile ou pas

# annee = input("Entrez une annee :  ") 
# if (annee % 4  | annee % 400 )  :
#     print(annee("annee est bissexile"))
# elif (annee % 100)  :
#     print(annee("annee not bissexile"))

# def calcul_annee_bissextile(annee):
#     return annee % 400== 0 or annee % 4 == 0   and  annee % 100 != 0 
# print(calcul_annee_bissextile(2100))

# fonction qui renvoie le nombre de voyelles dans une chaine de caracteres


def nombre_voyelle(text):
    i = 0 
    for lettre in text:
        if lettre in ['a' ,'e', 'i', 'o' ,'u' ,'y'] :
            i += 1 
         
print(nombre_voyelle("comment ca va"))
    
    # 2 fonction
def nb_voyelle(text):
     try:
        compteur = 0
        for lettre in text :
         if  nombre_voyelle(lettre):
                compteur += 1 
         return compteur
     except: 
          print("input incorrect")
     return -1 
print(nb_voyelle("comment ca va"))      

# fonction qui renvoie la table de multiplication de 1 a 10 "range "  

def table_multiplication():
    for num1 in range(1, 11):  
        for num2 in range(1, 11): 
            print(f"{num1} x {num2} = {num1 * num2}")
        print() 
print( table_multiplication()) 

# 2 function

# def table_multiplucation2 (a,b):
#     for n in range(1 , a+1):
#         for i in range(1, b+1):
#             print(f"{n*i:4}" , end = " |") 

# table_multiplucation2(2,2)



