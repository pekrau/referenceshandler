"Base classes for parsers and readers."

import contextlib
import json

import jsonpatch
import jsonschema

from . import csl_json_schema


class Container:
    "Container of references."

    def __init__(self):
        self._references = {}  # Key: id (str); value: reference (dict)

    def __getitem__(self, id):
        return self._references[id]

    def __contains__(self, id):
        return id in self._references

    def __len__(self):
        return len(self._references)

    def add(self, reference, validate=True):
        if validate:
            jsonschema.validate(instance=[reference], schema=csl_json_schema.schema)
        if reference["id"] in self._references:
            raise KeyError(f"reference '{reference['id']}' already in references")
        self._references[reference["id"]] = reference

    def references(self):
        return list(self._references.values())

    def write(self, filepath, indent=2):
        "Write the current references to a CSL JSON format file."
        with open(filepath, "w") as outfile:
            json.dump(self.references(), outfile, ensure_ascii=False, indent=indent)

    def modify(self, patches, validate=True, references=None):
        """Modify the references by applying patches in JSON Patch format.
        If `references` is None, then apply to the references of this container.
        `patches` is a dictionary with the `id` of a reference as key,
        and the JSON Patch to apply to the reference as a value.
        It is allowed to change the `id` of a reference, as long
        as the new `id` does not conflict with another.
        """
        references = references or self._references
        for id, patch in patches.items():
            try:
                reference = references[id]
            except KeyError:
                raise KeyError(f"no such reference '{id}' in references")
            oldid = reference["id"]
            patched = jsonpatch.JsonPatch(patch).apply(reference)
            if validate:
                jsonschema.validate(instance=[patched], schema=csl_json_schema.schema)
            if patched["id"] != oldid:
                if patched["id"] in references:
                    raise KeyError(
                        f"patched reference id '{patched['id']}' already in references"
                    )
                del references[oldid]
                references[patched["id"]] = patched


class BaseParser(Container):
    "Abstract class for parsing references from text content, converting to CSL JSON."

    def parse(self, text, validate=True):
        raise NotImplemented


class BaseStylist:
    """Abstract class for styling citations and references.
    This class must be inherited and implemented for a specific reference style.
    """

    def get_citation(self, reference):
        "Generate tokens building the citation given the reference."
        raise NotImplemented

    def get_record(self, reference):
        "Generate tokens building the bibliographic record for the given reference."
        raise NotImplemented

    def get_family_name(self, author):
        "Return the family name, with non-dropping particle if present."
        if particle := author.get("non-dropping-particle"):
            return f'{particle} {author["family"]}'
        else:
            return author["family"]

    def get_full_name(
        self, author, family_first=False, givens_initial=True, given_first_full=True
    ):
        "Return the full name, specified by the flags."
        if particle := author.get("non-dropping-particle"):
            family = f'{particle} {author["family"]}'
        elif not family_first and (particle := author.get("dropping-particle")):
            family = f'{particle} {author["family"]}'
        else:
            family = author["family"]
        if suffix := author.get("suffix"):
            family += f" {suffix}"
        givens = author.get("given", "").split()
        if givens_initial:
            if given_first_full:
                given = givens[0]
                if len(given) > 1:
                    givens[0] = given + " "
            else:
                givens[0] = givens[0].upper()[0]
            for pos, given in enumerate(givens[1:], start=1):
                parts = given.split("-")
                givens[pos] = "".join([p.upper()[0] for p in parts])
        given = "".join(givens)
        if family_first:
            return f"{family}, {given}"
        else:
            return f"{given} {family}"

    def get_isbn(self, reference):
        "Return the ISBN, if any."
        try:
            isbn = reference["ISBN"]
        except KeyError:
            return None
        isnb = isbn.replace("-", "")
        if len(isbn) == 9:
            isbn = "0" + isbn
        return isbn

    def get_year(self, reference, bc=False):
        """Return the year of the publication: from original-date, if available,
        otherwise from `issued`.
        If `bc` is True, render negative year as `yearBC` and years less than 1000
        as `yearAD`.
        """
        year = reference.get("original-date", reference["issued"])["date-parts"][0][0]
        if bc:
            try:
                year = int(year)
            except ValueError:  # Give up.
                pass
            else:
                if year < 0:
                    year = f"{-year}BC"
                elif year < 1000:
                    year = f"{year}AD"
        return year
