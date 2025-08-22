print("Hej och välkommen till min restuarang!")

name = input("Vad heter du?")

print("Men trevligt att råkas " + name + ", välkommen till Sveriges bästa restuarang.")
mat = ""
while len(mat) == 0:
    meny= input("Skulle du vilja se vår meny?")
    if meny == "nej":
        print("Vad menar du?")
    elif meny == "ja":
        print("Absolut, här får du!")

    print(""+ name +" ~läser menyn~")

    mat= input("Privat fångad öring, med lyxig sås med riven potatis. En månads honungs-marinerad ryggbiff med goldflakes, tillbehör rödvinsås. Eller Dagens rätt")
    if mat =="öringen":
        print("Otroligt val min vän, detta kommer bli en upplevelse.")
    elif mat =="ryggbiffen":
        print("Underbart val!")
    elif mat =="dagens":
        print("oj, detta kommer verkligen, verkligen bli en upplevelse.")





