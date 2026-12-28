---
name: ste-documentation
description: Review or improve documentation using ASD-STE100 or Simplified Technical English principles. Use when asked for an STE-inspired documentation review or rewrite.
---

# STE-inspired documentation review

Review English technical prose for clarity and consistency. This is a
screening review inspired by ASD-STE100, not an official compliance check or
certification. The standard includes writing rules and a controlled dictionary;
a spellchecker or this skill cannot substitute for them.

The [official overview](https://www.asd-ste100.org/about_STE.html) and
[FAQ](https://www.asd-ste100.org/STE_faq.html) explain the principles and how
to obtain the standard. The sentence-length screening limits below are
also described by [SKYbrary](https://skybrary.aero/articles/simplified-technical-english-ste).

If the user provides an applicable official issue and dictionary, consult them
for any exact rule or vocabulary claim and cite the issue and relevant
rule or entry. Check words in context, including their meaning and part of
speech, and apply the relevant rules for technical terms. A project glossary
alone does not establish approval. Otherwise, describe findings as advisory;
do not guess which words, meanings, or parts of speech are approved or assign
rule numbers.
Even with those references, report what was checked and what remains
unverified; do not claim certification. Do not reproduce or distribute the
standard or its dictionary. If a full conformity review is requested without
the applicable issue and dictionary, ask for access rather than treating this
screening as a substitute.

## Workflow

1. **Set scope.** Review the requested files, sections, or directory recursively.
   If no scope is supplied, use the selected document if available; otherwise
   ask for a file or directory. List inaccessible or skipped content in the
   result. Apply the checks to English prose; identify other languages as
   unreviewed. Treat narrative or personal writing as a request for clarity
   advice, not a reason to erase the author's voice.
2. **Separate prose from literals.** Review reader-facing prose in headings,
   lists, tables, admonitions, link labels, image descriptions, and page titles
   or descriptions. Preserve Markdown structure, link targets, anchors,
   front-matter keys and nonprose values, code fences, commands, inline code,
   UI labels, identifiers, configuration values, diagrams, citations, and
   quotations. Review the prose around these literals without changing them.
3. **Classify and review.** Classify each sentence in context as procedural
   (a step or safety instruction) or descriptive. Check every in-scope
   sentence against the criteria below; use the relevant criteria for its
   purpose. Verify the surrounding context before suggesting a change.
4. **Report or fix.** Report findings without editing by default. If the user
   asks for fixes, make focused edits to the requested prose, preserve its
   meaning, and recheck the changed text. Run relevant existing documentation
   checks when appropriate and report their results or limitations.

## Review criteria

- **Precision:** Prefer familiar, consistent terms and explicit subjects.
  Flag unclear pronouns, unexplained acronyms, idioms, dense noun phrases,
  and wording with multiple plausible meanings. Preserve necessary technical
  terms; suggest a definition rather than an inaccurate substitute.
- **Sentences:** Prefer short, direct sentences with one main idea. Flag
  sentences over **20 words** in procedures or **25 words** in descriptions
  as advisory screening findings. These thresholds do not prove compliance.
  For a reproducible approximate count, count reader-visible, whitespace-separated
  tokens containing a letter or digit; count hyphenated words and contractions
  as one token. Include visible link text and inline code, but exclude markup,
  link targets, and standalone punctuation. Count each sentence across source
  line breaks. Do not split sentences at abbreviations, decimals, or periods
  inside links, paths, or code; do not count fragments or fenced code as sentences.
- **Instructions:** Prefer direct active instructions, with conditions and
  prerequisites before the action. Keep distinct actions easy to follow and
  retain their order, scope, platform, expected results, and optional or
  mandatory status. Prefer active voice in descriptions when the actor is
  known; do not invent an actor when it is unknown.
- **Safety and meaning:** Preserve warnings, constraints, consequences,
  quantities, permissions, and technical behavior. Flag an ambiguous or
  safety-critical statement for the appropriate subject-matter expert instead
  of guessing its meaning or silently changing it.

## Output

Start with the reviewed scope and identify this as an STE-inspired screening.
For each finding, provide the file and starting line, impact (high, medium,
or low), the criterion, the original text, a suggested revision or a specific
clarification request, and the reason. For length findings, include the count
and applicable screening limit. Group repeated findings only if every location
is listed. Put the most consequential findings first: use high impact for
potentially unsafe or materially misleading instructions, medium for ambiguity
that can mislead readers, and low for clarity or style improvements.

Conclude with skipped content and verification limits, including whether the
official dictionary and rules were checked. If there are no findings, say so
without implying full STE compliance.

Example:

- `docs/example.md:12` — low, sentence length: 22 words; procedural limit 20.
  - Original: “If you want to install Ghostty on your computer, use the Homebrew command shown in the code block in the next section.”
  - Suggested: “To install Ghostty on your computer, run the Homebrew command in the code block in the next section.”
  - Reason: The revision removes filler while retaining the action and location.
