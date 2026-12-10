"Parse references from BibTex format text, converting to CSL JSON."

import calendar
import string

import bibtexparser as bp
import bibtexparser.middlewares as bpm

from .base import BaseParser

MONTHS = dict(
    [
        (name.lower(), number)
        for number, name in enumerate(calendar.month_name[1:], start=1)
    ]
)
MONTHS.update(
    dict(
        [
            (name.lower(), number)
            for number, name in enumerate(calendar.month_abbr[1:], start=1)
        ]
    )
)


class BibtexParser(BaseParser):
    """Parse references from BibTex format text, converting to CSL JSON.
    The references are added to the current.
    """

    def parse(self, text, validate=True):
        layers = [
            bpm.NormalizeFieldKeys(),  # Normalize field keys to lowercase.
            bpm.MonthIntMiddleware(),  # Replace month values with month numbers.
            bpm.SeparateCoAuthors(),  # Co-authors separated as list of strings.
            bpm.SplitNameParts(),  # Individual Names split into first, von, last, jr parts.
        ]
        self.library = bp.parse_string(text, append_middleware=layers)
        for entry in self.library.entries:
            self.add(self.convert_entry(entry), validate=validate)

    def convert_entry(self, entry):
        "Convert a BibTex entry into a CSL JSON reference."
        self.reference = reference = {"id": entry.key.casefold()}
        self.entry = entry
        match entry.entry_type:
            case "article":
                reference["type"] = "article-journal"
            case "book":
                reference["type"] = "book"
            case "inbook":
                reference["type"] = "chapter"
            case "incollection":
                reference["type"] = "collection"
            case "inproceedings":
                reference["type"] = "paper-conference"
            case _:
                raise ValueError(f"cannot handle BibTex type '{entry.entry_type}'")
        self.set("title")
        self.set_names("author")
        self.set_names("editor")
        self.set("container-title", "journal")
        self.set("volume")
        self.set("issue")
        self.set("issue", "number")
        if field := entry.get("pages"):
            reference["page"] = field.value.replace("--", "-")
        self.set("edition")
        if year := entry.get("year"):
            if month := entry.get("month"):
                month = month.value
            else:
                month = None
            reference["issued"] = self.convert_date(year.value, month)
        self.set("abstract")
        self.set("language")
        self.set("publisher")
        self.set("publisher-place", "address")
        self.set("keyword", "keywords")
        for key in ["doi", "isbn", "issn", "pmid", "pmcid", "url"]:
            self.set(key.upper(), key)
        return reference

    def set(self, ikey, ekey=None):
        if field := self.entry.get(ekey or ikey):
            self.reference[ikey] = field.value

    def set_names(self, key):
        if field := self.entry.get(key):
            self.reference[key] = self.convert_names(field.value)

    def convert_names(self, value):
        "Convert the value into list of CSL JSON names."
        assert isinstance(value, list)
        assert len(value) == 0 or isinstance(value[0], bpm.NameParts)
        result = []
        for parts in value:
            name = {}
            if parts.first:
                name["given"] = " ".join(parts.first)
            if parts.last:
                name["family"] = " ".join(parts.last)
            if parts.von:
                name["non-dropping-particle"] = " ".join(parts.von)
            if parts.jr:
                name["suffix"] = " ".join(parts.jr)
            result.append(name)
        return result

    def convert_date(self, year, month):
        "Convert year and month to a CSL JSON date."
        date = [year]
        day = None
        if month:
            parts = month.split("#")
            if len(parts) == 2 and parts[1]:
                month = MONTHS[parts[1].strip().casefold()]
                day = int("".join([c for c in parts[0] if c in string.digits]))
            elif len(parts) == 1 and parts[0]:
                month = MONTHS[parts[0].strip().casefold()]
            else:
                pass  # Let the month value be as-is.
        if month:
            date.append(str(month))
            if day:
                date.append(str(day))
        return {"date-parts": [date]}
