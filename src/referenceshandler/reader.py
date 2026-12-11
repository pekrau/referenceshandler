"Read references from file(s) and optionally apply patches to the references."

import pathlib

import jsonpatch

from .base import Container
from .bibtexparser import BibtexParser
from .risparser import RisParser
from .cslparser import CslParser


class Reader(Container):
    "Read references from file(s) and optionally apply patches to the references."

    def read(self, filepath, format=None, patches=None, validate=True):
        """Read the references file. The references are added to the current.
        - The `format` is determined from the filepath extension, unless
          it is explicitly given. The current formats are: 'bibtex', 'ris'.
        - The `patches` argument should be a dictionary with the `id`
          of a reference as key, and the JSON Patch to apply to it as value.
          The patches are applied before the references are added to those
          currently read, allowing the `id` of a reference to be changed.
        """
        filepath = pathlib.Path(filepath)
        if format is None:
            format = filepath.suffix.lstrip(".")
        match format:
            case "bib" | "bibtex" | "BibTex":
                parser = BibtexParser()
            case "ris" | "RIS":
                parser = RisParser()
            case "csl" | "CSL JSON" | "csljson" | "csl-json":
                parser = CslParser()
            case _:
                raise ValueError(f"unknown format '{format}'")
        parser.parse(filepath.read_text(), validate=validate)
        references = parser.references()

        if patches:
            self.modify(patches, validate=validate, references=references)

        for reference in references:
            self.add(
                reference, validate=False
            )  # Validation already done, if specified.
