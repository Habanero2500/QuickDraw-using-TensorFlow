def salaire_mensuel(salaire_annuel) : 
    return salaire_annuel/12

def salaire_hebdomadaire(salaire_mensuel) : 
    return salaire_mensuel/4

def salaire_horaire(salaire_hebdomadaire, heures_travaillees) : 
    return salaire_hebdomadaire / heures_travaillees

salaire_annuel = int(input("veuillez saisir votre salaire annuel :"))
heures = int(input("Combien d'heures travaillez-vois par semaine ? "))
print("Votre salaire mensuel est de ", salaire_mensuel(salaire_annuel))
print("Votre salaire hebdo est de ", salaire_hebdomadaire(salaire_mensuel(salaire_annuel)))
print("Votre salaire horaire est de ", salaire_horaire(salaire_hebdomadaire(salaire_mensuel(salaire_annuel)), heures))
