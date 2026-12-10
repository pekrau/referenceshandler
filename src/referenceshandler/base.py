"Base classes for parsers and readers."

import json

import jsonpatch
import jsonschema

from . import csl_json_schema


class Container:
    "Container of references."

    def __init__(self):
        self._references = {}  # Key: id (str); value: reference (dict)

    def __getitem__(self, key):
        return self._references[key]

    def __contains__(self, key):
        return key in self._references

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
        """Modify the references by applying JSON Patch.
        If `references` is None, then apply to the references of this container.
        `patches` is a dictionary with the `id` of a reference as key,
        and the JSON Patch to apply to the reference as a value.
        It is allowed to change the `id` of a reference, as long
        as the new `id` does not conflict with another.
        """
        references = references or self._references
        for key, patch in patches.items():
            try:
                reference = references[key]
            except KeyError:
                raise KeyError(f"no such reference '{key}' in references")
            oldid = reference["id"]
            patched = jsonpatch.JsonPatch(patch).apply(reference)
            if validate:
                jsonschema.validate(instance=[patched], schema=csl_json_schema.schema)
            if patched["id"] != oldid:
                if patched["id"] in references:
                    raise KeyError(f"patched reference id '{patched['id']}' already in references") 
                del references[oldid]
                references[patched["id"]] = patched


class BaseParser(Container):
    "Abstract class for parsing references from text content, converting to CSL JSON."

    def parse(self, text, validate=True):
        raise NotImplemented
