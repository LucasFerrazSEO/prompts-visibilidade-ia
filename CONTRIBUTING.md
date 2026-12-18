**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thank you for helping improve this library. New niches, better wording,
translation fixes and new patterns to leave out are welcome through
[GitHub Issues](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/issues)
or a pull request.

## What a prompt must follow

1. **Customer's voice.** It is written the way a person who buys the
   service would ask, not in marketing jargon.
2. **No brand in recommendation and source prompts.** Brand names only go
   in the entity group, through the `{marca}` marker.
3. **Location in the text.** When the intent is local, the city goes in
   `{cidade}` and, if needed, the neighborhood in `{bairro}`. No "near me"
   without a place.
4. **Not leading.** It does not suggest the answer or ask the AI to agree.
5. **No promise.** It does not state results, rules or facts as true. A
   question about what a professional council allows asks, it does not
   answer.

## How to suggest a niche

Open an issue or a pull request with:

- the niche name in Portuguese, English and Spanish;
- the five slot values (`sing`, `plur`, `need`, `service`, `tipo`) in the
  three languages, checked by reading the templates with them filled in;
- one to three questions that people in that niche really ask, and where
  the wording came from (People also ask, autocomplete, forum, customer
  calls).

## Pull request

1. Edit only `data/biblioteca.json`. The CSV, the generated JSON and the
   README tables are generated.
2. Prompt ids are built from the niche id and never change. A new wording
   is a new prompt, never an edit of an existing one.
3. Do not use the `|` character in any text.
4. Run `python scripts/build.py` and commit the changed files.

## Corrections

Translation and grammar fixes in the English and Spanish versions are
patch releases. A change to the Portuguese text of an existing prompt
breaks the series, so it becomes a new prompt with a new id.
