#برنامه شبیه‌سازی حساب بانکی
tedad = int(input("تعداد حساب بانکی "))
hesabha = [] 
for i in range(tedad):
    name = input("نام صاحب حساب {i+1} ")
    mojodi = float(input("موجودی اولیه"))
    hesabha[name] = mojodi
while True:
    print("منوی عملیات بانکی ")
    print("نمایش موجودی همه حساب‌ها")
    print("سپرده‌گذاری")
    print(" برداشت")
    print("نمایش حساب‌هایی با موجودی بیشتر از میانگین")
    print("خروج")
    antckab = input("گزینه مورد نظر را وارد کنید: ")
    if antckab == "1":
        print("موجودی حساب‌ها ")
        for name, balance in hesabha.items():
            print("{name}  {balance}")
    elif antckab == "2":
        name = input("نام حساب")
        if name in hesabha:
            mablagh = float(input("مبلغ سپرده"))
            hesabha[name] += mablagh
            print("سپرده‌گذاری انجام شد")
        else:
            print("حسابی با این نام وجود ندارد")
    elif antckab == "3":
        name = input("نام حساب ")
        if name in hesabha:
            mablagh = float(input("مبلغ برداشت"))
            if mablagh <= hesabha[name]:
                hesabha[name] -= mablagh
                print("برداشت انجام شد")
            else:
                print("موجودی کافی نیست!")
        else:
            print("حسابی با این نام وجود ندارد")
    elif antckab == "4":
        miangin = sum(hesabha.values()) / len(hesabha)
        print("میانگین موجودی: {miangin}")
        print(" حساب‌های بیشتر از میانگین ")
        for name, mojoodi in hesabha.items():
            if mojoodi > miangin:
                print("{name}{mojoodi}")
    elif antckab == "5":
        print("خروج از برنامه")
        break
    else:
        print("گزینه نامعتبر")
