"""Library to read, access and write references from file(s) and
optionally apply patches to the references.
"""

import pathlib

import jsonpatch

from .base import Container
from .bibtexparser import BibtexParser
from .risparser import RisParser
from .cslparser import CslParser


class Library(Container):
    """Library to read, access and write references from file(s)
    and optionally apply patches to the references.
    """

    def read(self, filepath, format=None, patches=None, validate=True):
        """Read the references file, adding to the current references.
        - The `format` is determined from the filepath extension, unless
          it is explicitly given. The current formats are: 'bibtex', 'ris', 'csl'.
        - The `patches` argument should be a dictionary with the `id`
          of a reference as key, and the JSON Patch to apply to it as value.
          The patches are applied before the references are added to those
          currently read, allowing the `id` of a reference to be changed.
        """
        filepath = pathlib.Path(filepath)
        if format is None:
            format = filepath.suffix.lstrip(".")
        self.read_text(filepath.read_text(), format=format, patches=patches, validate=validate)

    def read_text(self, text, format, patches=None, validate=True):
        """Read the bibliography text, adding to the current references
        The currently allowed formats are: 'bibtex', 'ris', 'csl'.
        """
        match format:
            case "bibtex" | "bib" | "BibTex":
                parser = BibtexParser()
            case "ris" | "RIS":
                parser = RisParser()
            case "csl" | "CSL JSON" | "csljson" | "csl-json":
                parser = CslParser()
            case _:
                raise ValueError(f"unknown format '{format}'")
        parser.parse(text, validate=validate)
        references = parser.references()
        if patches:
            self.modify(patches, validate=validate, references=references)
        for reference in references:
            # Validation already done, if specified.
            self.add(reference, validate=False)
