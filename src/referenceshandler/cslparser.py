"Parse references from CSL JSON text."

import json

from .base import BaseParser


class CslParser(BaseParser):
    """Parse references from CSL JSON text.
    The references are added to the current.
    """

    def parse(self, text, validate=True):
        for entry in json.loads(text):
            self.add(entry, validate=validate)
