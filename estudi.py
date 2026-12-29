import contextlib
import csv
import io
import os
import random
import statistics
import sys
import time
from multiprocessing import Pool

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from joc import joc
from qlearn import qlearn

"""
Estudi del Q-learning. Fa molts entrenaments i partides, i desa taules (.csv) i gràfiques (.png) a la carpeta resultats.

    python estudi.py            Estudi complet (5 llavors)
    python estudi.py rapid      Prova ràpida (2 llavors)

Cal tenir instal·lat matplotlib: pip install matplotlib

Experiments:
    1. Corba d'aprenentatge.
    2. Comparació de la política apresa amb l'aleatòria i amb repetir sempre la mateixa acció.
    3. Efecte d'alpha, gamma, el decreixament de la temperatura i els intervals.
    4. Caigudes del govern segons el malestar màxim.

Cada experiment es repeteix amb diferents llavors. Els resultats són la mitjana de les llavors i la seva desviació.
"""

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultats")
PARTIDES = 1_000 #Partides que es juguen per avaluar cada política.
FINESTRA = 500 #Episodis que s'agrupen a cada punt de la corba d'aprenentatge.

#Valors que es proven. Es canvia un sol paràmetre cada cop, la resta es queda com a qlearn.py.
PROVES = {
    "alpha": (0.01, 0.05, 0.1, 0.3),
    "gamma": (0, 0.5, 0.9, 0.99),
    "decreixament": (0.995, 0.999, 0.9995, 0.9998),
    "intervals": ("pocs", "normals", "molts"),
    "malestarMaxim": (1.25, 1.5, 2, 4),
}

INTERVALS = {
    "pocs": ((100, 300), (100,), (40,)),
    "molts": (tuple(range(25, 200, 12)) + (200, 225, 250, 275, 300, 350, 400, 500, 600),
              (12, 25, 37, 50, 75, 100, 125, 150, 175, 200, 300, 400, 600),
              (10, 20, 30, 40, 50, 60, 70)),
}

BLAU = "#257de0"
TARONJA = "#f47230"
AQUA = "#00b894"
GRIS = "#b8b8b8"
TEXT = "#191919"
TEXT_SUAU = "#666666"


def creaAgent(parametre, valor):

    if parametre is None or valor == "normals":
        return qlearn()

    if parametre == "intervals":
        malestar, rate, oficines = INTERVALS[valor]
        return qlearn(intervalsMalestar=malestar, intervalsRate=rate, intervalsOficines=oficines)

    return qlearn(**{parametre: valor})


def triaAccio(agent, politica, estat):

    if politica == "apresa":
        return agent.millorAccio(estat)
    elif politica == "aleatoria":
        return random.choice(agent.accions[estat])
    elif politica in agent.accions[estat]:
        return politica
    return "noIntervencio"


def jugaPartides(agent, politica):
    #Juga partides sense aprendre i retorna les mesures mitjanes.
    recompensa = 0
    anysJugats = 0
    caigudes = 0
    malestarPerAny = [0]*agent.anysEpisodi
    ratePerAny = [0]*agent.anysEpisodi
    accions = {}

    for partida in range(PARTIDES):

        agent.reiniciaJoc()
        any = 0

        while any < agent.anysEpisodi and not agent.governCaigut():
            nom_accio = triaAccio(agent, politica, agent.obtenirEstat())
            agent.joc.efectuaAccio(nom_accio)

            recompensa += agent.obtenirRecompensa()
            accions[nom_accio] = accions.get(nom_accio, 0) + 1
            malestarPerAny[any] += agent.joc.mercat.poblacio.malestar
            ratePerAny[any] += agent.joc.mercat.fonsInversio.rate
            any += 1

        anysJugats += any
        if agent.governCaigut():
            caigudes += 1

        #Si el govern ha caigut, la resta d'anys es queden amb els últims valors.
        while any < agent.anysEpisodi:
            malestarPerAny[any] += agent.joc.mercat.poblacio.malestar
            ratePerAny[any] += agent.joc.mercat.fonsInversio.rate
            any += 1

    return {
        "recompensa": recompensa/PARTIDES,
        "malestar": sum(malestarPerAny)/PARTIDES/agent.anysEpisodi,
        "malestarFinal": malestarPerAny[-1]/PARTIDES,
        "rateFinal": ratePerAny[-1]/PARTIDES,
        "caigudes": 100*caigudes/PARTIDES,
        "malestarPerAny": [valor/PARTIDES for valor in malestarPerAny],
        "accions": {nom: 100*vegades/anysJugats for nom, vegades in accions.items()},
    }


def feina(entrada):
    #Una unitat de treball. S'executa en un procés a part, per aprofitar tots els nuclis.
    tipus, parametre, valor, llavor = entrada

    random.seed(llavor)

    if tipus == "politica":
        #Aquestes polítiques no aprenen res, no cal entrenar.
        return entrada, jugaPartides(creaAgent(None, None), valor)

    agent = creaAgent(parametre, valor)

    with contextlib.redirect_stdout(io.StringIO()):
        agent.train()

    estats = len(agent.Qtable)
    historial = agent.historial

    #La mateixa llavor per avaluar totes les configuracions.
    random.seed(10_000 + llavor)
    resultat = jugaPartides(agent, "apresa")
    resultat["estats"] = estats
    resultat["episodis"] = len(historial)
    resultat["corba"] = [statistics.mean(historial[i:i + FINESTRA])
                         for i in range(0, len(historial) - FINESTRA + 1, FINESTRA)]

    if parametre == "malestarMaxim" or parametre is None:
        resultat["caigudesAtzar"] = jugaPartides(agent, "aleatoria")["caigudes"]

    return entrada, resultat


def mitjana(resultats, mesura):
    return statistics.mean([r[mesura] for r in resultats])


def desviacio(resultats, mesura):
    if len(resultats) < 2:
        return 0
    return statistics.stdev([r[mesura] for r in resultats])


def desaTaula(nom, capcalera, files):
    with open(os.path.join(CARPETA, nom), "w", newline="", encoding="utf-8-sig") as fitxer:
        escriptor = csv.writer(fitxer)
        escriptor.writerow(capcalera)
        escriptor.writerows(files)


def preparaGrafica(eix, titol, eixX="", eixY=""):
    eix.set_title(titol, loc="left", fontsize=12, color=TEXT, pad=12)
    eix.set_xlabel(eixX, color=TEXT_SUAU)
    eix.set_ylabel(eixY, color=TEXT_SUAU)
    eix.tick_params(colors=TEXT_SUAU, length=0)
    eix.set_axisbelow(True)
    for vora in ("top", "right", "left"):
        eix.spines[vora].set_visible(False)
    eix.spines["bottom"].set_color("#d9d9d9")


def desaGrafica(figura, nom):
    figura.tight_layout()
    figura.savefig(os.path.join(CARPETA, nom), dpi=150, facecolor="white")
    plt.close(figura)


def graficaCorba(base):

    punts = min(len(r["corba"]) for r in base)
    episodis = [(i + 1)*FINESTRA for i in range(punts)]
    mitjanes = [statistics.mean([r["corba"][i] for r in base]) for i in range(punts)]
    minims = [min(r["corba"][i] for r in base) for i in range(punts)]
    maxims = [max(r["corba"][i] for r in base) for i in range(punts)]

    figura, eix = plt.subplots(figsize=(8, 4.5))
    eix.fill_between(episodis, minims, maxims, color=BLAU, alpha=0.18, linewidth=0, label="Mínim i màxim de les llavors")
    eix.plot(episodis, mitjanes, color=BLAU, linewidth=2, label="Mitjana")
    eix.grid(axis="y", color="#ececec")
    eix.legend(frameon=False, loc="lower right", labelcolor=TEXT_SUAU)
    preparaGrafica(eix, "Corba d'aprenentatge", "Episodi", "Recompensa per partida")
    desaGrafica(figura, "1_corba_aprenentatge.png")

    desaTaula("1_corba_aprenentatge.csv", ["episodi", "recompensa_mitjana", "minim", "maxim"],
              zip(episodis, mitjanes, minims, maxims))


def graficaPolitiques(politiques):

    ordre = sorted(politiques, key=lambda nom: mitjana(politiques[nom], "recompensa"))
    valors = [mitjana(politiques[nom], "recompensa") for nom in ordre]
    errors = [desviacio(politiques[nom], "recompensa") for nom in ordre]
    colors = [BLAU if nom == "apresa" else GRIS for nom in ordre]

    figura, eix = plt.subplots(figsize=(8, 5.5))
    eix.barh(ordre, valors, height=0.6, color=colors, xerr=errors, error_kw={"ecolor": TEXT_SUAU, "elinewidth": 1})
    eix.axvline(0, color="#a0a0a0", linewidth=1)

    marge = (max(valors + [0]) - min(valors + [0]))*0.02
    for i in range(len(ordre)):
        costat = 1 if valors[i] >= 0 else -1
        eix.text(valors[i] + costat*(errors[i] + marge), i, f"{valors[i]:.1f}", va="center",
                 ha="left" if costat == 1 else "right", color=TEXT, fontsize=9)
    eix.margins(x=0.12)
    preparaGrafica(eix, "Recompensa per partida de cada política", "Recompensa per partida (més alta és millor)")
    desaGrafica(figura, "2_politiques.png")

    files = []
    for nom in reversed(ordre):
        fila = [nom]
        for mesura in ("recompensa", "malestar", "malestarFinal", "rateFinal", "caigudes"):
            fila += [round(mitjana(politiques[nom], mesura), 4), round(desviacio(politiques[nom], mesura), 4)]
        files.append(fila)

    desaTaula("2_politiques.csv", ["politica", "recompensa", "desv", "malestar_mitja", "desv", "malestar_final", "desv",
                                   "rate_final", "desv", "caigudes_%", "desv"], files)


def graficaEvolucio(politiques):

    series = (("apresa", "Apresa", BLAU), ("aleatoria", "Aleatòria", TARONJA), ("noIntervencio", "No fer res", AQUA))
    figura, eix = plt.subplots(figsize=(8, 4.5))
    columnes = []

    for nom, etiqueta, color in series:
        files = [r["malestarPerAny"] for r in politiques[nom]]
        valors = [statistics.mean(any) for any in zip(*files)]
        eix.plot(range(1, len(valors) + 1), valors, color=color, linewidth=2, label=etiqueta)
        columnes.append(valors)

    eix.set_ylim(bottom=0)
    eix.grid(axis="y", color="#ececec")
    eix.legend(frameon=False, loc="upper left", labelcolor=TEXT_SUAU)
    preparaGrafica(eix, "Evolució del malestar", "Any", "Malestar mitjà (més baix és millor)")
    desaGrafica(figura, "3_evolucio_malestar.png")

    desaTaula("3_evolucio_malestar.csv", ["any", "apresa", "aleatoria", "noIntervencio"],
              [[i + 1] + [columna[i] for columna in columnes] for i in range(len(columnes[0]))])


def graficaAccions(apresa):

    noms = list(joc().govern.accions)
    percentatges = {nom: statistics.mean([r["accions"].get(nom, 0) for r in apresa]) for nom in noms}
    ordre = sorted(noms, key=percentatges.get)
    valors = [percentatges[nom] for nom in ordre]

    figura, eix = plt.subplots(figsize=(8, 5))
    eix.barh(ordre, valors, height=0.6, color=BLAU)
    for i in range(len(ordre)):
        eix.text(valors[i] + max(valors)*0.015, i, f"{valors[i]:.1f} %", va="center", color=TEXT, fontsize=9)
    eix.margins(x=0.12)
    preparaGrafica(eix, "Accions que tria la política apresa", "% dels anys")
    desaGrafica(figura, "4_accions_apreses.png")

    desaTaula("4_accions_apreses.csv", ["accio", "%_dels_anys"], [[nom, percentatges[nom]] for nom in reversed(ordre)])


def graficaParametres(proves, referencia, nomReferencia):

    figura, eixos = plt.subplots(1, 4, figsize=(12, 4), sharey=True)
    files = []

    for eix, parametre in zip(eixos, ("alpha", "gamma", "decreixament", "intervals")):

        valors = PROVES[parametre]
        mitjanes = [mitjana(proves[parametre, valor], "recompensa") for valor in valors]
        errors = [desviacio(proves[parametre, valor], "recompensa") for valor in valors]

        eix.errorbar(range(len(valors)), mitjanes, yerr=errors, fmt="o", markersize=8, color=BLAU, elinewidth=2)
        eix.axhline(referencia, color=TEXT_SUAU, linewidth=1, linestyle="--")
        eix.set_xticks(range(len(valors)), [str(valor) for valor in valors])
        eix.margins(x=0.15)
        eix.grid(axis="y", color="#ececec")
        preparaGrafica(eix, parametre)

        for valor in valors:
            resultats = proves[parametre, valor]
            files.append([parametre, valor, round(mitjana(resultats, "recompensa"), 4),
                          round(desviacio(resultats, "recompensa"), 4), round(mitjana(resultats, "malestar"), 4),
                          round(mitjana(resultats, "estats")), round(mitjana(resultats, "episodis"))])

    eixos[0].set_ylabel("Recompensa per partida", color=TEXT_SUAU)
    figura.text(0.01, 0.01, "Línia discontínua: " + nomReferencia + " cada any, la millor política fixa. Barres: desviació entre llavors.",
                color=TEXT_SUAU, fontsize=9)
    figura.tight_layout(rect=(0, 0.05, 1, 1))
    figura.savefig(os.path.join(CARPETA, "5_parametres.png"), dpi=150, facecolor="white")
    plt.close(figura)

    desaTaula("5_parametres.csv", ["parametre", "valor", "recompensa", "desv", "malestar_mitja", "estats", "episodis"], files)


def graficaCaigudes(proves):

    limits = PROVES["malestarMaxim"]
    figura, eix = plt.subplots(figsize=(8, 4.5))
    files = []

    for desplacament, mesura, etiqueta, color in ((-0.18, "caigudes", "Apresa", BLAU), (0.18, "caigudesAtzar", "Aleatòria", TARONJA)):
        for i in range(len(limits)):
            resultats = proves["malestarMaxim", limits[i]]
            valor = mitjana(resultats, mesura)
            eix.bar(i + desplacament, valor, width=0.33, color=color, label=etiqueta if i == 0 else None,
                    yerr=desviacio(resultats, mesura), error_kw={"ecolor": TEXT_SUAU, "elinewidth": 1})
            eix.text(i + desplacament, valor + desviacio(resultats, mesura) + 1, f"{valor:.1f} %", ha="center", color=TEXT, fontsize=9)

    for limit in limits:
        resultats = proves["malestarMaxim", limit]
        files.append([limit] + [round(f(resultats, m), 4) for m in ("caigudes", "caigudesAtzar") for f in (mitjana, desviacio)])

    eix.set_xticks(range(len(limits)), [str(limit) for limit in limits])
    eix.set_ylim(bottom=0)
    eix.legend(frameon=False, labelcolor=TEXT_SUAU)
    preparaGrafica(eix, "Governs que cauen segons el malestar màxim", "malestarMaxim", "% de partides")
    desaGrafica(figura, "6_caigudes.png")

    desaTaula("6_caigudes.csv", ["malestarMaxim", "apresa_%", "desv", "aleatoria_%", "desv"], files)


def escriuResum(politiques, proves, millorFixa, llavors):

    linies = ["RESUM DE L'ESTUDI", f"{llavors} llavors, {PARTIDES} partides per avaluació", ""]

    linies.append("Recompensa per partida (mitjana ± desviació entre llavors)")
    for nom in sorted(politiques, key=lambda nom: -mitjana(politiques[nom], "recompensa")):
        r = politiques[nom]
        linies.append(f"  {nom:26s} {mitjana(r, 'recompensa'):8.2f} ± {desviacio(r, 'recompensa'):.2f}"
                      f"   malestar {mitjana(r, 'malestar'):.2f}")

    diferencia = mitjana(politiques["apresa"], "recompensa") - mitjana(politiques[millorFixa], "recompensa")
    linies += ["", f"La política apresa fa {diferencia:+.2f} punts respecte a la millor política fixa ({millorFixa}).", ""]

    linies.append("Millor valor de cada paràmetre (si la diferència és menor que la desviació, no és concloent)")
    for parametre in ("alpha", "gamma", "decreixament", "intervals"):
        millor = max(PROVES[parametre], key=lambda valor: mitjana(proves[parametre, valor], "recompensa"))
        r = proves[parametre, millor]
        linies.append(f"  {parametre:14s} {str(millor):8s} {mitjana(r, 'recompensa'):8.2f} ± {desviacio(r, 'recompensa'):.2f}")

    text = "\n".join(linies)
    print("\n" + text)
    with open(os.path.join(CARPETA, "resum.txt"), "w", encoding="utf-8") as fitxer:
        fitxer.write(text + "\n")


def executa(llavors):

    os.makedirs(CARPETA, exist_ok=True)
    inici = time.time()

    normal = creaAgent(None, None)
    fixes = list(joc().govern.accions)
    feines = []

    for llavor in range(llavors):
        feines.append(("entrena", None, None, llavor))
        for politica in ["aleatoria"] + fixes:
            feines.append(("politica", None, politica, llavor))
        for parametre, valors in PROVES.items():
            for valor in valors:
                #Els valors que ja té qlearn.py són l'entrenament normal, no cal repetir-lo.
                if valor != "normals" and valor != getattr(normal, parametre, None):
                    feines.append(("entrena", parametre, valor, llavor))

    #Els resultats es guarden agrupats per configuració.
    resultats = {}
    with Pool() as processos:
        fetes = 0
        for (tipus, parametre, valor, llavor), resultat in processos.imap_unordered(feina, feines):
            resultats.setdefault((tipus, parametre, valor), []).append(resultat)
            fetes += 1
            print(f"\r{fetes}/{len(feines)} simulacions", end="", flush=True)

    base = resultats["entrena", None, None]

    politiques = {"apresa": base}
    for politica in ["aleatoria"] + fixes:
        politiques[politica] = resultats["politica", None, politica]

    proves = {}
    for parametre, valors in PROVES.items():
        for valor in valors:
            proves[parametre, valor] = resultats.get(("entrena", parametre, valor), base)

    millorFixa = max(fixes, key=lambda nom: mitjana(politiques[nom], "recompensa"))

    graficaCorba(base)
    graficaPolitiques(politiques)
    graficaEvolucio(politiques)
    graficaAccions(base)
    graficaParametres(proves, mitjana(politiques[millorFixa], "recompensa"), millorFixa)
    graficaCaigudes(proves)
    escriuResum(politiques, proves, millorFixa, llavors)

    print(f"\nFet en {(time.time() - inici)/60:.1f} minuts. Resultats a {CARPETA}")


if __name__ == "__main__":

    if len(sys.argv) > 1 and sys.argv[1] == "rapid":
        executa(2)
    else:
        executa(5)
