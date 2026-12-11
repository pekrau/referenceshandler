"Test parsing of RIS into CSL JSON."

from referenceshandler.risparser import RisParser


def test_ris():
    parser = RisParser()
    parser.parse(RIS)
    references = parser.references()
    assert len(references) == 5
    import json

    with open("ris.json", "w") as outfile:
        json.dump(references, outfile, ensure_ascii=False, indent=2)


RIS = """TY  - JOUR
AU  - Lie-Panis, Julien
AU  - Fitouchi, Léo
AU  - Baumard, Nicolas
AU  - André, Jean-Baptiste
TI  - Why human societies adopt rigid moral rules: The efficiency-robustness
      trade-off
T2  - Proc. Natl. Acad. Sci. U. S. A.
JF  - Proceedings of the National Academy of Sciences of the United States of America
VL  - 123
IS  - 28
SP  - e2535467123
PY  - 2026
DA  - 2026/7/14
Y2  - 2026/7/21
PB  - National Academy of Sciences
AB  - Humans are capable of remarkably flexible moral judgment. Yet societies
      rely on rigid rules-obligations and prohibitions that apply categorically,
      even when case-by-case reasoning could yield better outcomes. Why would a
      species capable of flexibility bind itself to rigid rules? We propose that
      rigid rules arise as social technologies for managing ambiguity about
      noncooperation. People often have legitimate reasons for failing to
      cooperate, yet those reasons are typically opaque to observers, allowing
      opportunists to disguise selfishness as justified hardship. We formalize
      this idea with a game-theoretic model. Two cooperative equilibria emerge:
      a flexible norm that accommodates legitimate excuses but is vulnerable to
      exploitation, and a rigid norm that closes this loophole by mandating
      cooperation even when inefficient. Comparing these equilibria reveals an
      efficiency-robustness trade-off: Flexibility maximizes welfare when trust
      is secure, whereas rigidity preserves cooperation when trust is fragile.
      This explains why rigid rules prevail in interactions with strangers,
      formal institutions, or in tight societies, while flexibility is more
      common when trust is secure.
SN  - 0027-8424
DO  - 10.1073/pnas.2535467123
UR  - http://dx.doi.org/10.1073/pnas.2535467123
UR  - https://www.pnas.org/doi/abs/10.1073/pnas.2535467123
UR  - https://www.pnas.org/doi/10.1073/pnas.2535467123
UR  - https://pnas.org/doi/10.1073/pnas.2535467123
UR  - https://www.pnas.org/doi/pdf/10.1073/pnas.2535467123
UR  - https://www.ncbi.nlm.nih.gov/pubmed/42418482
KW  - cooperation
KW  - deontology
KW  - evolutionary game theory
KW  - morality
KW  - norms
KW  - cooperation
KW  - Homo sapiens
KW  - morality
KW  - Philosophy
KW  - Att konfrontera lejonen
KW  - Human evolution
L1  - All Papers/Philosophy/Lie-Panis et al. 2026 - Why human societies adopt rigid moral rules - The efficiency-robustness trade-off.pdf
ER  - 

TY  - BOOK
AU  - Williams, Daniel
AU  - Wilkinson, Sam
AU  - Miyazono, Kengo
TI  - The Social Roots of Delusions
PY  - 2026
DA  - 2026/7/2
PB  - Oxford University Press
CY  - Oxford, England
SN  - 9780192874177
KW  - cooperation
KW  - culture
KW  - evolution
KW  - Homo sapiens
KW  - psychology
KW  - rationality, post-
KW  - Att konfrontera lejonen
KW  - Human evolution
KW  - Social Sciences
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 3 The Puzzle of Popular Delusions.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 7 Existing Social Accounts of Clinical Delusions.pdf
L1  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - The Social Roots of Delusions.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 9 The Social Insensitivity of Clinical Delusions.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 4 The Social Roots of Popular Delusions.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - Preface.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - References.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 1 A New Kind of Social Animal.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 6 Individualistic Accounts of Clinical Delusions.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 2 Why Do We Call People Delusional.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 5 The Social Scaffolding of Popular Delusions.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - ch 8 The Social Determinants and Focus of Clinical Delusions.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - Conclusion.pdf
L4  - All Papers/Att konfrontera lejonen/Williams et al. 2026 - Index.pdf
ER  - 

TY  - JOUR
AU  - Venkataraman, Vivek V
AU  - Hagen, Edward H
AU  - Stibbard-Hawkes, Duncan
AU  - Hames, Raymond
AU  - Lew-Levy, Sheina
AU  - Jang, Haneul
AU  - Glowacki, Luke
AU  - Hoffman, Jordie
AU  - Kramer, Karen
AU  - Davis, Helen Elizabeth
AU  - Starkweather, Kathrine
AU  - Hewlett, Barry
AU  - Garfield, Zachary H
AU  - Kelly, Robert L
TI  - The meanings and dividends of man the Hunter
T2  - Evol. Hum. Behav.
JF  - Evolution and Human Behavior: Official Journal of the Human Behavior and Evolution Society
VL  - 47
IS  - 3
SP  - 106840
PY  - 2026
DA  - 2026/5/1
Y2  - 2026/3/17
PB  - Elsevier BV
AB  - The phrase Man the Hunter is associated with disparate meanings across
      communities of scholars, journalists, and the public, which has led to
      unnecess…
SN  - 1090-5138
DO  - 10.1016/j.evolhumbehav.2026.106840
UR  - http://dx.doi.org/10.1016/j.evolhumbehav.2026.106840
UR  - https://www.sciencedirect.com/science/article/pii/S109051382600019X
UR  - https://linkinghub.elsevier.com/retrieve/pii/S109051382600019X
KW  - sociology, gender
KW  - cooperation
KW  - culture
KW  - Homo sapiens
KW  - evolution
KW  - history
KW  - Att konfrontera lejonen
KW  - Human evolution
KW  - Social Sciences
L1  - All Papers/Att konfrontera lejonen/Venkataraman et al. 2026 - The meanings and dividends of man the Hunter.pdf
ER  - 

TY  - INPR
AU  - Smaldino, Paul E
TI  - The varieties of cultural selection
T2  - SocArXiv
PY  - 2026
DA  - 2026/3/30
Y2  - 2026/4/3
AB  - Evolution requires variation, transmission, and selection. Formal
      theorizing on cultural evolution has largely focused on transmission
      processes. Though the boundary between transmission and selection can be
      blurry at times, I focus on selection and introduce a taxonomy of cultural
      selection processes. These can be sorted into two broad classes: source
      selection and content selection, each with several subcategories. This
      framework identifies cultural attraction, often discussed as distinct from
      selection, as form of transformative selection, offering a more
      integrative and consilient view of how cultural variation is selectively
      transmitted. More generally, this taxonomy provides a unifying language
      for discussing cultural evolution and highlights important but
      underdeveloped research areas for theoretical investigation.
DO  - 10.31235/osf.io/z2m5e_v2
UR  - https://osf.io/preprints/socarxiv/z2m5e_v3
UR  - http://dx.doi.org/10.31235/osf.io/z2m5e_v2
UR  - https://osf.io/z2m5e_v2
KW  - culture
KW  - evolution
KW  - Att konfrontera lejonen
KW  - Human evolution
KW  - Social Sciences
L1  - All Papers/Att konfrontera lejonen/Smaldino 2026 - The varieties of cultural selection.pdf
ER  - 

TY  - JOUR
AU  - Mathew, Sarah
AU  - Boyd, Robert
TI  - Forty-five years of progress after a key paper about the evolution of
      cooperation
T2  - Nature
JF  - Nature
VL  - 651
IS  - 8107
SP  - 894-895
PY  - 2026
DA  - 2026/3/26
Y2  - 2026/3/23
PB  - Springer Science and Business Media LLC
AB  - A 1981 publication showed how cooperators can prevail over defectors,
      laying the foundation for how the evolution of cooperation between
      unrelated individuals is studied. A 1981 publication showed how
      cooperators can prevail over defectors, laying the foundation for how the
      evolution of cooperation between unrelated individuals is studied.
SN  - 0028-0836
DO  - 10.1038/d41586-026-00802-7
UR  - http://dx.doi.org/10.1038/d41586-026-00802-7
UR  - https://www.nature.com/articles/d41586-026-00802-7
KW  - psychology
KW  - review
KW  - Human evolution
KW  - Att konfrontera lejonen
KW  - Social Sciences
L1  - All Papers/Human evolution/Mathew and Boyd 2026 - Forty-five years of progress after a key paper about the evolution of cooperation.pdf
ER  - 
"""
