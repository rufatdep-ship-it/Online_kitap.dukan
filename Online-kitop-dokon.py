kitaplar: dict = {"Yulduzli tunlar": 8.0, "Alpomish": 5.0, "Robinzon Kruzo": 7.0, "Dunyoning ishlari": 6.0}
savat: list = []
balans: float = 30.0
dukan: str = "KITAP DÚKANI"
menyu: tuple = ("1. Kitaplar", "2. Qo'siw", "3. Savat", "4. To'lew", "5. Balans", "6. Shiǵiw")


def menyu_korsatis():
    print(f"\n--- {dukan} ---")
    for p in menyu:
        print(p)


def kitablarni_korsatis():
    print(f"\nSani: {len(kitaplar)}")
    for k, b in kitaplar.items():
        print(f"{k}: ${b:.1f}")


def savatga_qosis():
    ati = input("Kitap: ").strip().title()
    if ati in kitaplar:
        savat.append(ati)
        print("Qosildi.")
    else:
        print("Joq.")


def savatni_korsatis() -> float:
    if len(savat) == 0:
        print("\nSavat bos.")
        return 0.0
    jami: float = 0.0
    for k in savat:
        jami += kitaplar[k]
        print(f"- {k} (${kitaplar[k]:.1f})")
    print(f"Jami: ${jami:.1f}")
    return jami


def tolov_qilis(b: float) -> float:
    jami = savatni_korsatis()
    if jami == 0:
        return b
    if input("Tastiyiqlaysiz ba? (awa/yaq): ").strip().lower() != "awa":
        print("Biykar.")
        return b
    if b >= jami:
        b -= jami
        savat.clear()
        print(f"To'landi. Balans: ${b:.1f}")
    else:
        print("Mablaǵ jetarli emes.")
    return b


islep_tur: bool = True
while islep_tur:
    menyu_korsatis()
    t = input("Tanlaw: ").strip()
    if t == "1":
        kitablarni_korsatis()
    elif t == "2":
        savatga_qosis()
    elif t == "3":
        savatni_korsatis()
    elif t == "4":
        balans = tolov_qilis(balans)
    elif t == "5":
        print(f"Balans: ${balans:.1f}")
    elif t == "6":
        print("Xayr!")
        islep_tur = False
    else:
        print("Qáte.")
