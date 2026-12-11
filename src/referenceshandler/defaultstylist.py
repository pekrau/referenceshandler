"Default reference styling; similar but not same as the CSE Name-Year specification."

from .base import BaseStylist


class DefaultStylist(BaseStylist):
    "Default reference styling; similar but not same as the CSE Name-Year specification."

    def get_citation(self, reference):
        "Generate tokens building the citation given the reference."
        author = reference["author"]
        if len(author) == 1:
            name = self.get_family_name(author[0])
        elif len(author) == 2:
            name = f'{self.get_family_name(author[0])} and {self.get_family_name(author[1])}'
        else:
            name = f'{self.get_family_name(author[0])} et al.'
        yield f"{name} {self.get_year(reference)}"

    def get_record(self, reference):
        "Generate tokens building the bibliographic record for the given reference."
        authors = reference.get("author")
        yield self.get_full_name(authors[0], family_first=True)
        for author in authors[1:]:
            yield ", "
            if author is authors[-1]:
                yield "and "
            yield self.get_full_name(author)
        yield ". "
        yield self.get_year(reference)
        yield ". "
        match reference["type"]:
            case "book":
                yield from self.get_reference_book(reference)
            case "article-journal":
                yield from self.get_reference_article_journal(reference)
            case _:
                yield reference["title"].rstrip(".")
                yield ". "

    def get_reference_book(self, reference):
        "Generate tokens for the rest of the reference for a book."
        yield "__italic__"
        yield reference["title"].rstrip(".")
        yield "__italic__"
        yield "."
        publisher = reference.get("publisher")
        if place := reference.get("publisher-place"):
            yield " "
            yield place
            if publisher:
                yield ": "
                yield publisher
                yield "."
        elif publisher:
            yield " "
            yield publisher
            yield "."
        if isbn := self.get_isbn(reference):
            yield " ISBN "
            yield isbn

    def get_reference_article_journal(self, reference):
        "Generate tokens for the rest of the reference for an article-journal."
        yield reference["title"].rstrip(".")
        yield "."
        yield "__italic__"
        yield reference["container-title"].rstrip(".")
        yield "."
        yield "__italic__"
        if volume := reference.get("volume"):
            yield " "
            yield volume
            if issue := reference.get("issue"):
                yield "("
                yield issue
                yield ")"
            if page := reference.get("page"):
                yield ":"
                yield page
            yield "."
        if doi := reference.get("DOI"):
            yield " DOI "
            yield doi

    def get_year(self, reference):
        return reference.get("original-date", reference["issued"])["date-parts"][0][0]
