"Test styling using the DefaultStylist."

from referenceshandler.bibtexparser import BibtexParser
from referenceshandler.defaultstylist import DefaultStylist


def test_stylist():
    "Test the output from DefaultStylist."
    parser = BibtexParser()
    parser.parse(BIBTEX)
    references = parser.references()
    assert len(references) == 2
    stylist = DefaultStylist()
    citation = build_string(stylist.get_citation(references[0]))
    assert citation == "Lie-Panis et al. 2026"
    record = build_string(stylist.get_record(references[0]))
    assert (
        record
        == "Lie-Panis, Julien , Léo  Fitouchi, Nicolas  Baumard, and Jean-Baptiste  André. 2026. Why human societies adopt rigid moral rules: The efficiency-robustness trade-off._Proc. Natl. Acad. Sci. U. S. A._ 123(28):e2535467123."
    )
    citation = build_string(stylist.get_citation(references[1]))
    assert citation == "Williams et al. 2026"
    record = build_string(stylist.get_record(references[1]))
    assert (
        record
        == "Williams, Daniel , Sam  Wilkinson, and Kengo  Miyazono. 2026. _The Social Roots of Delusions_. Oxford, England: Oxford University Press."
    )


def build_string(generator):
    result = []
    for token in generator:
        match token:
            case "__italic__":
                result.append("_")
            case "__bold__":
                result.append("**")
            case _:
                result.append(token)
    return "".join(result)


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
"""
