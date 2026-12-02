userInput = input("Enter your user : ")
passwordInput = input("Enter your password : ")

if userInput == "toey" and passwordInput == "1234":
    Aprice = 10
    Bprice = 20
    Cprice = 30
    Dprice = 40

    print("------Welcome to mama shop-----")
    print("Apple : ", Aprice, "THB")
    print("Bacon : ", Bprice, "THB")
    print("Cafe : ", Cprice, "THB")
    print("Duck : ", Dprice, "THB")

    # ถามจำนวนของสินค้าแต่ละอย่างตรงๆ (ไม่ซื้อให้ใส่ 0)
    amountA = int(input("Apple amount (0 = none) : "))
    amountB = int(input("Bacon amount (0 = none) : "))
    amountC = int(input("Cafe amount (0 = none) : "))
    amountD = int(input("Duck amount (0 = none) : "))

    total = Aprice * amountA + Bprice * amountB + Cprice * amountC + Dprice * amountD

    print("------Summary-----")
    print("Apple x", amountA, ":", Aprice * amountA, "THB")
    print("Bacon x", amountB, ":", Bprice * amountB, "THB")
    print("Cafe x", amountC, ":", Cprice * amountC, "THB")
    print("Duck x", amountD, ":", Dprice * amountD, "THB")
    print("Total :", total, "THB")
else:
    print("Username or password is incorrect")
