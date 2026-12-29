#IF----ELSE STATEMENT
car="Vehicle"
bike="two wheeler"
if car=="Vehicle":
    print("True")
else:
    print("False")

#IF----ELIF----ELSE STATEMENT
fruits=["Guava","Mango","Kiwi","Water apple"]
vegetables=["Carrot","Beet root","Potato","Tomato"]
if "Carrot" in fruits:
    print("Carrot is a fruits")
elif "Carrot" in vegetables:
    print("Carrot is a vegetable")
else:
    print("Carrot is neither fruit nor vegetable")

#NESTED IF STATEMENT
numbers=(5,9,7,4,7,10)
if 10 in numbers:
    if 5 in numbers:
      print("5 is present in numbers")
    else:
       print("5 is not present in numbers")
else:
    print("10 is not present in numbers")