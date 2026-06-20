# function qui verifie si une annee est bissextile ou pas

# def isBissextile():
#     annee = int(input("entrez un annee :  "  ))
#     if annee %400 == 0 or (annee % 4 == 0 and annee % 100 != 0):
#         print ("annee est bissexstile")
#     else:
#         print("annee n'est pas bissxetile")
# isBissextile()

# def isVoyelle():
#     text = input("entrez une text : ")
#     for letter in text :
#      if letter.lower () in ["a","e","i","u","o","u","y"]:

#       print("text a des voyelle ")
#       return
#     else:
#         print("text n'a  pas des voyelle")
# isVoyelle()

# def isNumerExiste():
#     number = input("entrez un number : ")
#     for num in number :
#         if num in [ "1","3","5","7","9"]:
#             print("number is impair")
#         else:
#             print ("number is not pair")
# isNumerExiste()

# def isNumberPair():
#     number = int(input("enterz un number : "))
#     if number % 2 == 0  :
#        print("number is pair")
#     else:
#         print("number is immmmpair")
# isNumberPair()
 

# def isNumberExist():
#       number = int(input("Enterz un number : "))
#       if  number in range(1,10):
#          print("the number is exist" )
#       else:
#          print("number is not exist")    
# isNumberExist()

# def isPositive():
#     number =   int(input("Enterz un number : "))
#     if number > 0 :
#         print("number is positive!!")
#     else:
#         print("number positve or zero !!")
# isPositive()

# def countLetter():
#     texte = input("entrez un texte: ")
#     count = 0

#     for letter in texte:
#        count = count + 1

#     print(count)

# countLetter()

# def findVoyelle():
#     text = input("Entrez une text : ")
#     found = False
#     for lettre in text :
#         if lettre.lower() in ["a","e","i","o","u","y"]: 
#           print(lettre)
#           found = True
#     if found == False:
#          print("tout les lettre consonne")
# findVoyelle()

# def table5():
#    number = range(1,11)
#    for i in number:
#       print(f"5 x {i} = {5*i}")
# table5()    

# def tabl6() :
#     number = range(1,11)
#     for num in number:
#      print(f"6 x {num} = {num*6}")
# tabl6()

# def foundTable(number ):
#     for num in range(1,11) :
#         print(f"{number }x {num} = {number*num} ")
# foundTable(3)



def summNumber():
    numbers = [1, 2, 3, 4, 5 ,6]

    total = 0
    for num in numbers:
        total += num

    print(total)

summNumber()



# def list_mots2(text):
#     return text.split() 
#     print(list_mots2("hi my name is balkis"  )
# )


# def list_mots3(text):
#          return text.split()
# mots = list_mots3("hi i am from the thirt fonction")
# print(" ------- ".join(mots))
  

