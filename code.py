from _pyrepl.commands import clear_screen
from idlelib.macosx import hideTkConsole
from readline import clear_history

done=False
maxi=0
auction_dict={}
while done==False:
    name = input("Enter your name: ").upper()
    price = float(input("Enter biding price: "))
    auction_dict[name] = price
    choice=input("Anyother biding Yes or No ? ")
    while choice!="Yes" and choice!="No":
        print("Please enter either Yes or No")
        choice=input("Anyother biding Yes or No ? ")
    if choice == "No":
        done = True
    elif choice == "Yes":
        done = False

print(auction_dict)
highest_bid=max(auction_dict.values())
bider_name = [k for k, v in auction_dict.items() if v == highest_bid]
print(bider_name,highest_bid)
