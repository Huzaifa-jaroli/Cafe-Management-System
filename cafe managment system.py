menu = {
     "Barger":40,
     "Snadwich":30,
     "French fry":40,
     "Hot coffee":20,
     "Cold coffee":55,
}

print("Wellcome to our snack world")
print("Barger :40\n Snadwich:30\n French fry:40\n Hot coffee:20\n Cold coffee:55")

ordered_total=0

item1=input("Enter the name of item you want :")
if item1 in menu:
    ordered_total=+menu[item1]
    print("your item is added to your order",item1)
else:
    print("odered item is not available yet!")

another_order=input("Do you want to add another item? (yes\no)")
if another_order=="yes":
    item2=input("Enter another item you want :")
    if item2 in menu:
        ordered_total=+menu[item2]
        print("your item is added to your order",item2)
    else:
        print("odered item is not available yet!")
print("The total amount of item is :",ordered_total)
    