
from datetime import date


class Equipement:

    # États autorisés
    ETATS_AUTORISES = ("neuf", "en service", "en panne")

    # Durée de garantie en jours
    garantie_jours = 730

    def __init__(self, identifiant, type_eq, date_achat, etat="neuf"):

        # Vérification de l'identifiant
        if not self.identifiant_valide(identifiant):
            raise ValueError(f"Identifiant invalide : '{identifiant}'")

        self._identifiant = identifiant
        self.type_equipement = type_eq
        self.date_achat = date_achat

        # Utilisation du setter pour vérifier l'état
        self.etat = etat

    # ---------------------------------
    # IDENTIFIANT EN LECTURE SEULE
    # ---------------------------------

    @property
    def identifiant(self):
        return self._identifiant

    @staticmethod
    def identifiant_valide(texte):

        if not isinstance(texte, str):
            return False

        if len(texte) < 2:
            return False

        return texte[0].isalpha() and texte[1:].isdigit()

    # ---------------------------------
    # GESTION DE L'ETAT
    # ---------------------------------

    @property
    def etat(self):
        return self._etat

    @etat.setter
    def etat(self, valeur):

        if valeur not in self.ETATS_AUTORISES:
            raise ValueError(
                f"État invalide : '{valeur}' "
                f"(états autorisés : {', '.join(self.ETATS_AUTORISES)})"
            )

        self._etat = valeur

    # ---------------------------------
    # METHODES DE LA SEANCE 2
    # ---------------------------------

    def __str__(self):
        return (
            f"{self.identifiant} | "
            f"{self.type_equipement} | "
            f"{self.etat}"
        )

    def __repr__(self):
        return (
            f"Equipement('{self.identifiant}', "
            f"'{self.type_equipement}', "
            f"{self.date_achat!r}, "
            f"'{self.etat}')"
        )

    def changer_etat(self, nouvel_etat):
        self.etat = nouvel_etat

    def est_en_panne(self):
        return self.etat == "en panne"

    def anciennete(self):
        return (date.today() - self.date_achat).days

    def garantie_expiree(self):
        return self.anciennete() > self.garantie_jours

    # ---------------------------------
    # EGALITE ENTRE EQUIPEMENTS
    # ---------------------------------

    def __eq__(self, autre):

        if not isinstance(autre, Equipement):
            return NotImplemented

        return self.identifiant == autre.identifiant

    def __hash__(self):
        return hash(self.identifiant)

    # ---------------------------------
    # COMPARAISON POUR LE TRI
    # ---------------------------------

    def __lt__(self, autre):

        if not isinstance(autre, Equipement):
            return NotImplemented

        return (
            self.date_achat,
            self.identifiant
        ) < (
            autre.date_achat,
            autre.identifiant
        )

    # ---------------------------------
    # CREATION DEPUIS UNE LIGNE
    # ---------------------------------

    @classmethod
    def depuis_ligne(cls, ligne):

        elements = ligne.split(";")

        if len(elements) != 4:
            raise ValueError("La ligne doit contenir exactement 4 éléments")

        identifiant = elements[0]
        type_eq = elements[1]
        date_achat = date.fromisoformat(elements[2])
        etat = elements[3]

        return cls(identifiant, type_eq, date_achat, etat)
