"Test parsing of BibTex into CSL JSON."

from referenceshandler.bibtexparser import BibtexParser


def test_bibtex():
    parser = BibtexParser()
    parser.parse(BIBTEX)
    references = parser.references()
    assert len(references) == 7
    import json
    with open("bibtex.json", "w") as outfile:
        json.dump(references, outfile, ensure_ascii=False, indent=2)

def test_patch():
    parser = BibtexParser()
    parser.parse(BIBTEX)
    assert "lie-panis2026-qc" in parser
    assert parser["lie-panis2026-qc"]["id"] == "lie-panis2026-qc"
    assert "lie-panis2026" not in parser
    patches = {
        "lie-panis2026-qc":
        [dict(op="replace", path="/id", value="lie-panis2026")]
    }
    parser.modify(patches)
    assert "lie-panis2026-qc" not in parser
    assert "lie-panis2026" in parser
    import json
    with open("bibtex_patched.json", "w") as outfile:
        json.dump(parser.references(), outfile, ensure_ascii=False, indent=2)
    assert parser["lie-panis2026"]["id"] == "lie-panis2026"


BIBTEX = """@ARTICLE{Lie-Panis2026-qc,
title = "Why human societies adopt rigid moral rules: The efficiency-robustness trade-off",
author = "Lie-Panis, Julien and Fitouchi, Léo and Baumard, Nicolas and André, Jean-Baptiste",
journal = "Proc. Natl. Acad. Sci. U. S. A.",
publisher = "National Academy of Sciences",
volume =  123,
number =  28,
pages = "e2535467123",
abstract = "Humans are capable of remarkably flexible moral judgment. Yet societies rely on rigid rules-obligations and prohibitions that apply categorically, even when case-by-case reasoning could yield better outcomes. Why would a species capable of flexibility bind itself to rigid rules? We propose that rigid rules arise as social technologies for managing ambiguity about noncooperation. People often have legitimate reasons for failing to cooperate, yet those reasons are typically opaque to observers, allowing opportunists to disguise selfishness as justified hardship. We formalize this idea with a game-theoretic model. Two cooperative equilibria emerge: a flexible norm that accommodates legitimate excuses but is vulnerable to exploitation, and a rigid norm that closes this loophole by mandating cooperation even when inefficient. Comparing these equilibria reveals an efficiency-robustness trade-off: Flexibility maximizes welfare when trust is secure, whereas rigidity preserves cooperation when trust is fragile. This explains why rigid rules prevail in interactions with strangers, formal institutions, or in tight societies, while flexibility is more common when trust is secure.",
month =  "14~" # jul,
year =  2026,
keywords = "cooperation; deontology; evolutionary game theory; morality; norms",
doi = "10.1073/pnas.2535467123",
pmid =  42418482,
issn = "0027-8424,1091-6490",
language = "en"
}

@BOOK{Williams2026-bz,
title = "The Social Roots of Delusions",
author = "Williams, Daniel and Wilkinson, Sam and Miyazono, Kengo",
publisher = "Oxford University Press",
address = "Oxford, England",
month =  "2~" # jul,
year =  2026,
isbn =  9780192874177
}

@ARTICLE{Venkataraman2026-og,
title = "The meanings and dividends of man the Hunter",
author = "Venkataraman, Vivek V and Hagen, Edward H and Stibbard-Hawkes, Duncan and Hames, Raymond and Lew-Levy, Sheina and Jang, Haneul and Glowacki, Luke and Hoffman, Jordie and Kramer, Karen and Davis, Helen Elizabeth and Starkweather, Kathrine and Hewlett, Barry and Garfield, Zachary H and Kelly, Robert L",
journal = "Evol. Hum. Behav.",
publisher = "Elsevier BV",
volume =  47,
number =  3,
pages =  106840,
abstract = "The phrase Man the Hunter is associated with disparate meanings across communities of scholars, journalists, and the public, which has led to unnecess…",
month =  "1~" # may,
year =  2026,
doi = "10.1016/j.evolhumbehav.2026.106840",
issn = "1090-5138,1879-0607",
language = "en"
}

@ARTICLE{Smaldino2026-ol,
title = "The varieties of cultural selection",
author = "Smaldino, Paul E",
journal = "SocArXiv",
abstract = "Evolution requires variation, transmission, and selection. Formal theorizing on cultural evolution has largely focused on transmission processes. Though the boundary between transmission and selection can be blurry at times, I focus on selection and introduce a taxonomy of cultural selection processes. These can be sorted into two broad classes: source selection and content selection, each with several subcategories. This framework identifies cultural attraction, often discussed as distinct from selection, as form of transformative selection, offering a more integrative and consilient view of how cultural variation is selectively transmitted. More generally, this taxonomy provides a unifying language for discussing cultural evolution and highlights important but underdeveloped research areas for theoretical investigation.",
month =  "30~" # mar,
year =  2026,
doi = "10.31235/osf.io/z2m5e\\_v2",
language = "en"
}

@ARTICLE{Mathew2026-jx,
title = "Forty-five years of progress after a key paper about the evolution of cooperation",
author = "Mathew, Sarah and Boyd, Robert",
journal = "Nature",
publisher = "Springer Science and Business Media LLC",
volume =  651,
number =  8107,
pages = "894--895",
abstract = "A 1981 publication showed how cooperators can prevail over defectors, laying the foundation for how the evolution of cooperation between unrelated individuals is studied. A 1981 publication showed how cooperators can prevail over defectors, laying the foundation for how the evolution of cooperation between unrelated individuals is studied.",
month =  "26~" # mar,
year =  2026,
doi = "10.1038/d41586-026-00802-7",
issn = "0028-0836,1476-4687",
language = "en"
}
@ARTICLE{De_Waal2016-wh,
title = "Apes know what others believe",
author = "de Waal, Frans B M",
journal = "Science",
publisher = "American Association for the Advancement of Science",
volume =  354,
number =  6308,
pages = "39--40",
abstract = "Of all the human uniqueness claims proposed over the years, theory of mind enjoys perhaps the most prominent status. The term “theory of mind” refers to the ability to know what others know, that is, to attribute mental states such as intentions, goals, and knowledge to others. It is widely held to be unique to humans. Yet, given the results reported by Krupenye et al. on page 110 of this issue, this claim is starting to wobble ( 1 ). The authors show that apes can correctly anticipate where human actors will look for a hidden item, even if the apes know that the item is no longer there. Ironically, this finding brings us back to square one, because apes played a major role in the formulation of the theory of mind concept.",
month =  "7~" # oct,
year =  2016,
doi = "10.1126/science.aai8851",
issn = "0036-8075,1095-9203",
language = "en"
}
@BOOK{Popper2017-ox,
title = "Det öppna samhället och dess fiender",
author = "Popper, Karl",
publisher = "h:ström",
year =  2017,
isbn =  9789173270298,
language = "sv"
}
"""

if __name__ == "__main__":
    test_bibtex()
