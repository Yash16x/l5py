ac=int(input("Enter actual cost:"))
sp=int(input("Enter selling price:"))
if ac>sp:
    loss=ac-sp
    print("Loss=",loss,end="$")
elif ac<sp:
    profit=sp-ac
    print("Profit=",profit, end="$")
else:
    print("NO profit or loss")
