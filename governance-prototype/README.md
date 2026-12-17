# Governance prototype (draft strawman)

A small, runnable sketch of how a community's conditions on data use could be written down as a machine-checkable record. It is a **starting point for co-design**, not a standard and not a finished design. The fields, categories and rules here are the author's first guesses and should be changed by the communities and organisations who would actually use them.

## What is here

| File | Purpose |
|---|---|
| `consent_record.schema.json` | Draft JSON Schema: who the contributing group is, purpose, permitted and prohibited uses, retention, review, withdrawal |
| `validate.py` | Checks a record against the schema plus one extra rule: withdrawal must be allowed |
| `examples/` | One valid and one deliberately invalid record. All names are fictional |

## Try it

```
pip install jsonschema
python validate.py examples/valid_record.json examples/invalid_record.json
```

The first passes; the second fails because it disables withdrawal.

## Open questions for co-design

- Who legitimately speaks for a community, and how is that recorded?
- Which uses should be permitted, prohibited or case-by-case? The lists here are placeholders.
- How should withdrawal work for data already used to train a model?
- What does a meaningful community audit look like in practice, and who pays for it?
- How should the record work in settings with low connectivity or oral consent?

This prototype does not handle real data, identity, enforcement or legal compliance.
