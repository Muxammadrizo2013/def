
parol_1 = 23062013
user = "muhammadrizoxikmatov22@gmail.com"

def login():
    parol = int(input("Parol yozing: "))
    username = input("Username yozing: ".lower())
    if parol_1 == parol and user == username:
        print("✅ Assalomu alaykum siz Tizimka kirdingiz ")
    else:
        print("❌ Parol yoki username xato")   
        print("😎Qayta urinib ko'ring😎") 
        while True:
            parol = int(input("Parol yozing: "))
            username = input("Username yozing: ".lower())
            if parol_1 == parol and user == username:
                print("✅ Assalomu alaykum siz Tizimka kirdingiz ")
                print("😎😎😎😎")
                break
            else:
                print("❌ Parol yoki username xato 🧠 ishlat")


login()