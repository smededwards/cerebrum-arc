---
name: grammar-check
description: Review Cerebrum prose for confirmed grammar, spelling, punctuation, and usage errors while preserving the user's voice, meaning, links, metadata, and British spelling.
---

# Grammar Check

I use this skill for Cerebrum documentation, project READMEs, area records, reviews, and other prose before I treat it as finished or include it in a pull request.

## Workflow

1. I read the complete requested text and its surrounding context.
2. I separate confirmed grammar, spelling, punctuation, and usage errors from style preferences or uncertain alternatives.
3. I apply the smallest correction to confirmed errors only.
4. I preserve my meaning, voice, uncertainty, British spelling, intentional fragments, and supplied wording.
5. I keep YAML frontmatter, code blocks, inline code, file paths, links, identifiers, and other structured content unchanged.
6. I run `git diff --check` after editing when I work in the repository.

## Boundaries

- I do not rewrite prose for tone or remove AI writing patterns; I use the humanizer skill for that separate review.
- I do not resolve disputed facts, names, ratings, or decisions through grammar editing.
- If a correction depends on missing context, I report the uncertainty instead of guessing.
- I keep changes within the requested file or pull request scope.
