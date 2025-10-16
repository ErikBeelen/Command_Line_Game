
#Introductie + werking van spel.
print("Welkom, ik zal de game uitleggen.")
print("Jij hebt stats: hp, combat, defense en speed.")
print("HP bepaalt jouw levens. Je begint met 50 punten.")
print("Aanval bepaalt hoeveel schade je doet. Je begint met 30 punten.")
print("Verdediging bepaalt hoe goed jij schade kan nemen. Je begint met 1 punt.")
print("Snelheid bepaalt of je sneller bent dan je tegenstander. Je begint met 30 punten.")
print("Jouw doel is om 5 basen en hun troepen te verslaan, Elke baas heeft andere stats.")
print("Als je een gevecht verliest begint het spel opnieuw. Succes!")

#Zorgt evoor dat tegenstanders een random aantal damage kan doen.
import random

#Laat je stats en aantal drankjes zien.
def toon_stats():
    print(f"-----")
    print(f"Jouw Stats:")
    print(f"HP: {JouwLevensenergietotaal} | Aanval: {Jouwaanval} | Verdediging: {Jouwverdediging} | Snelheid: {Jouwsnelheid} | aantal drankjes: {drankje}")
    print(f"-----")

#Geeft de speler een keuze + foute keuze afhandeling.
def speler_keuze():
    while True:
        keuze = input("Wat wil je doen? Aanval, heal of stoppen: ").lower()
        print(f"-----")
        if keuze in ["aanval", "heal", "stoppen"]:
            return keuze
        else:
            print("Ongeldige keuze. Probeer opnieuw.")

#Checkt wat jouw keuze is + print als je niet genoeg drankjes hebt om te helen + stoppen.
def speler_uitvoering(actie):
    global JouwLevensenergietotaal, huidige_tegenstander

    if actie == "aanval":
        speler_aanval()
    elif actie == "heal":
        if not speler_heel():
            print("Je hebt geen drankjes meer. Kies een andere actie de volgende ronde.")
    elif actie == "stoppen":
        print("Je hebt het opgegeven. Het spel stopt.")
        print(f"Je hebt {verslagen_tegenstander} tegenstanders verslagen.")
        exit()

#Als je aanval koos, de speler de tegenstander aanvalt.
def speler_aanval():
    schade = Jouwaanval / huidige_tegenstander['verdediging']
    huidige_tegenstander['HP'] = max(huidige_tegenstander['HP'] - schade, 0)
    print(f"-----")
    print(f"Je hebt aangevallen! De gezondheid van de {huidige_tegenstander['naam']} is nu {huidige_tegenstander['HP']}")
    print(f"-----")

#Als je heal koos, de speler heelt hetzelf.
def speler_heel():
    global JouwLevensenergietotaal, drankje
    if drankje > 0:
        genezing = 50
        JouwLevensenergietotaal = min(JouwLevensenergietotaal + genezing, 50 * level)
        drankje -= 1
        print(f"Je hebt jezelf geheeld met {genezing} HP. Je HP is nu {JouwLevensenergietotaal}.")
        print(f"-----")
    else:
        print("Je hebt geen drankjes meer! Kies een andere actie.")
        print(f"-----")
        return False
    return True

#Tegenstander kan aanvallen.
def nieuwe_tegenstander():
    global huidige_tegenstander, troepen
    huidige_tegenstander = random.choice(troepen)

    #Tegenstander is tenminste level 1 en wordt beter op basis van jouw level
    min_level = max(level, 1)
    if huidige_tegenstander['naam'] == 'Wolf':
        huidige_tegenstander['HP'] = 40
        huidige_tegenstander['snelheid'] = 80 + 5 * min_level
    elif huidige_tegenstander['naam'] == 'Zombie':
        huidige_tegenstander['HP'] = 45
        huidige_tegenstander['snelheid'] = 50 + 5 * min_level
    elif huidige_tegenstander['naam'] == 'Mens':
        huidige_tegenstander['HP'] = 50
        huidige_tegenstander['snelheid'] = 60 + 5 * min_level

    #Verdediging en XP en Goud schalen met level
    huidige_tegenstander['verdediging'] = 1 + min_level * 0.5
    huidige_tegenstander['xp'] = 10 * min_level
    huidige_tegenstander['goud'] = 5 * min_level

    print(f"Een nieuwe tegenstander verschijnt: {huidige_tegenstander['naam']} met {huidige_tegenstander['HP']} HP!")

# Verhoog de schade die de tegenstander doet per level
def tegenstander_actie():
    global JouwLevensenergietotaal
    if huidige_tegenstander['HP'] > 0:
        min_level = max(level, 1)
        aanvalschade = random.randint(10, 20) * min_level
        schade = aanvalschade / Jouwverdediging
        JouwLevensenergietotaal = max(JouwLevensenergietotaal - schade, 0)
        print(f"{huidige_tegenstander['naam']} valt aan! Het doet {schade:.2f} schade. Jouw HP is nu {JouwLevensenergietotaal:.2f}.")
    else:
        print(f"{huidige_tegenstander['naam']} is verslagen en kan niet meer aanvallen.")

#Checkt of jij nog leeft.
def check():
    global JouwLevensenergietotaal, huidige_tegenstander, ervaring, goud, verslagen_tegenstander

    if JouwLevensenergietotaal <= 0:
        print("-----")
        print("Je bent dood.")
        print(f"Je hebt {verslagen_tegenstander} tegenstanders verslagen.")
        print("-----")
        opnieuw_starten()

    #Checkt of tegenstander nog leeft.
    if huidige_tegenstander['HP'] <= 0:
        print(f"-----")
        print(f"Je hebt {huidige_tegenstander['naam']} verslagen!")
        ervaring += huidige_tegenstander['xp']
        goud += huidige_tegenstander['goud']
        verslagen_tegenstander += 1
        print(f"Je hebt {huidige_tegenstander['xp']} XP en {huidige_tegenstander['goud']} goud gekregen. Totaal goud: {goud}.")
        print(f"Totaal aantal verslagen tegenstanders: {verslagen_tegenstander}")

        #Hersteld hp
        JouwLevensenergietotaal = 50 * max(level, 1)
        print(f"Je HP is volledig hersteld: Je hebt nu {JouwLevensenergietotaal} HP.")

        # Controleert op level_up
        if ervaring >= xp_nodig:
            level_up()

        # Vraagt of je naar de winkel wil
        winkel_optie()

#Geeft je de optie om naar de winkel te gaan.
def winkel_optie():
    print(f"-----")
    keuze = input("Wil je naar de winkel? Ja of nee: ").lower()
    print(f"-----")
    if keuze == "ja":
        toon_winkel()
    elif keuze == "nee":
        nieuwe_tegenstander()
    else:
        print("Ongeldige keuze. Probeer opnieuw.")
        winkel_optie()

#Winkel, als je producten wil kopen kan dat zolang je genoeg goud hebt. Laat ook je totaal aantal goud zien.
def toon_winkel():
    global goud, drankje
    while True:
        print(f"-----")
        print(f"Welkom in de winkel. Je hebt {goud} goud en {drankje} drankjes.")
        print(f"-----")
        print("1. Koop een drankje (+50 HP * jouw level) - 5 goud")
        print("2. Een beter wapen (+10 aanval) - 10 goud")
        print("3. Een betere uitrusting (+0.5 verdediging) - 10 goud")
        print("4. Verlaat de winkel")
        print(f"-----")
        keuze = input("Wat wil je kopen? (1, 2, 3 of 4): ")
        print(f"-----")

        if keuze == "1":
            if goud >= 5:
                drankje += 1
                goud -= 5
                print("Je hebt een drankje gekocht!")
            else:
                print("Je hebt niet genoeg goud!")
        elif keuze == "2":
            if goud >= 10:
                global Jouwaanval
                Jouwaanval += 10
                goud -= 10
                print("Je hebt je aanval verbeterd!")
            else:
                print("Je hebt niet genoeg goud!")
        elif keuze == "3":
            if goud >= 10:
                global Jouwverdediging
                Jouwverdediging += 0.5
                goud -= 10
                print("Je hebt je verdediging verbeterd!")
            else:
                print("Je hebt niet genoeg goud!")
        elif keuze == "4":
            print("Je verlaat de winkel.")
            break
        else:
            print("Ongeldige keuze.")
    nieuwe_tegenstander()


#Een level_up systeem. Bij elk level wordt jij en de tegenstander sterker.
def level_up():
    global level, ervaring, xp_nodig, Jouwaanval, Jouwsnelheid, JouwLevensenergietotaal
    level += 1
    ervaring = 0
    xp_nodig += 10
    Jouwaanval += 5
    Jouwsnelheid += 5
    JouwLevensenergietotaal += 10
    print(f"-----")
    print(f"Gefeliciteerd! Je bent nu level {level}")
    print("Je stats zijn beter geworden:")
    print(f"Jouw hp: {JouwLevensenergietotaal}, jouw aanval: {Jouwaanval}, jouw Verdediging: {Jouwverdediging} en jouw Snelheid: {Jouwsnelheid}")
    print(f"-----")

#Overwinning als je 15 tegenstanders hebt verslagen. Het vraagt of je door wil of niet.
def overwinning():
    global verslagen_tegenstander
    print("-----")
    print("Gefeliciteerd! Je hebt 15 tegenstanders verslagen en het spel gewonnen!")
    print("-----")
    keuze = input("Wil je verder spelen? Ja of nee: ").lower()

    if keuze == "ja":
        print("Nice! Het spel gaat door.")
        Game()
    elif keuze == "nee":
        print("Bedankt voor het spelen!")
        exit()
    else:
        print("Ongeldige keuze. Probeer opnieuw.")
        overwinning()

#Als je verloren of hebt opgegeven stopt het spel en wordt alles gereset.
def opnieuw_starten():
    global JouwLevensenergietotaal, Jouwaanval, Jouwverdediging, Jouwsnelheid, drankje, goud, ervaring, level, xp_nodig, verslagen_tegenstander, eind

    JouwLevensenergietotaal = 50
    Jouwaanval = 30
    Jouwverdediging = 1
    Jouwsnelheid = 30
    drankje = 1
    goud = 0
    ervaring = 0
    level = 0
    xp_nodig = 20
    verslagen_tegenstander = 0
    eind = 0

    print("-----")
    exit("De game is beëindigt.")
    print("-----")

    Game()

#Start game en vergelijkt de snelheid om te bepalen wie begint.
def Game():
    global Jouwsnelheid, huidige_tegenstander, eind

    while True:
        # Controle voor overwinning
        if verslagen_tegenstander == 15 and eind == 0:
            eind += 1
            overwinning()
            return

        if JouwLevensenergietotaal <= 0:
            print("Je bent verslagen en kunt niet meer doorgaan. Het spel stopt.")
            opnieuw_starten()

        print(f"-----")
        toon_stats()
        print(f"-----")
        print(f"{huidige_tegenstander['naam']} staat klaar om te vechten.")
        print(f"-----")

        actie = speler_keuze()

        #Stoppen heeft prioriteit
        if actie == "stoppen":
            speler_uitvoering(actie)

        if Jouwsnelheid > huidige_tegenstander['snelheid']:
            speler_uitvoering(actie)
            if huidige_tegenstander['HP'] > 0:
                tegenstander_actie()
        elif Jouwsnelheid < huidige_tegenstander['snelheid']:
            tegenstander_actie()
            if JouwLevensenergietotaal > 0:
                speler_uitvoering(actie)
        else:
            #Bij een gelijke snelheid, kiest de game willekeurig wie er begint.
            beurt = random.choice(["speler", "tegenstander"])
            if beurt == "speler":
                speler_uitvoering(actie)
                if huidige_tegenstander['HP'] > 0:
                    tegenstander_actie()
            else:
                tegenstander_actie()
                if JouwLevensenergietotaal > 0:
                    speler_uitvoering(actie)

        check()

#Speler stats.
JouwLevensenergietotaal = 50
Jouwaanval = 30
Jouwverdediging = 1
Jouwsnelheid = 60
drankje = 1
goud = 0
ervaring = 0
level = 0
xp_nodig = 20
verslagen_tegenstander = 0
eind = 0

#Array met zwakke troepen.
troepen = [
    {"naam": "Wolf", "HP": 40, "verdediging": 1, "snelheid": 80, "xp": 10 + 10 * level, "goud": 5},
    {"naam": "Zombie", "HP": 45, "verdediging": 1, "snelheid": 50, "xp": 5 + 5 * level, "goud": 5},
    {"naam": "Mens", "HP": 50, "verdediging": 1, "snelheid": 60, "xp": 15 + 15 * level, "goud": 10}
]

#Stuurt je door naar de overwinningsscherm als je 15 tegenstanders hebt verslagen of kiest een willekeurige tegenstander.
if verslagen_tegenstander == 15:
    overwinning()
else:
    huidige_tegenstander = random.choice(troepen)

#Voert de code uit.
Game()