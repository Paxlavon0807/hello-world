     # BMI ko'rsatkichini hisoblash !!!!!
def bmi_hisobla(ism,boy,vazn):
    """Foydalanuvchining bmi hisoblash uchun dastur"""
    bmi=vazn/(boy*boy)
    print(f"{ism.title()}, sizning bmi ko'rsatgichingiz: {bmi:.1f}")
ism=input("Ismingizni kiriting!")
boy=float(input("Boyingiz necha m ?"))
vazn=float(input("Vazningiz necha kg ?"))
bmi_hisobla(ism, boy, vazn)
