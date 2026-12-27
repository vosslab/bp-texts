# Writing textbook page descriptions

Help students decide which page to open. Write one or two short sentences in the YAML
`description` field of each numbered page. The same text appears on the parent's navigation
card and under the page title.

The description answers "Is this the page I need?" Once students open a lesson, the
objectives tell them what to practice and the takeaways give them results they can use.
See [LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md).

## Check the lesson

- Read the actual lesson before writing its summary. For a chapter or unit, skim its child
  pages to identify the main questions and level of detail.
- Include only ideas, examples, and skills the lesson supports. Check worked problems and
  linked media before promising a calculation, interpretation, or demonstration.
- If you compare the lesson with homework, record gaps in your review notes. Keep the preview
  focused on the skills the lesson actually develops.
- Use a transcript or captions when you summarize a lesson based on a video. When a topic is
  still being developed, state that directly and identify the planned content.

## Match the page's scope

- For a unit, connect the major topics around a question or an idea students can recognize.
- For a chapter, name its central theme and the main skills or explanations it develops.
- For a section or subsection, name the concept and preview the comparison, calculation,
  prediction, or explanation that the lesson provides.
- For an exercise or answer page, name the kind of problem students can practice or check.
  Save the solution for the page.
- For a subsection within a longer page, put its preview under the subsection heading.
  See [FILE_FORMATS.md](FILE_FORMATS.md#headings-and-assets) for the markup.

## Keep the preview direct

- Start with the topic. Use concrete verbs such as compare, calculate, interpret, or predict.
- Give enough detail to help students choose a page. Keep the lesson's explanation on the page.
- Write each description so it stands on its own. Use topic names in place of section numbers or
  references to what the student has already read.
- Use ASCII punctuation and plain wording for scientific symbols where possible.

## Choose between nearby lessons

"Compare ways to separate proteins" could describe several pages in the chromatography
section. The [ion exchange lesson](../books/biochem/ch05/05.03.03.md) names the property
that matters and the prediction students can make.

```yaml
description: >-
  Ion exchange chromatography separates proteins by charge. Distinguish anion and cation
  exchange columns and predict how added salt helps release retained proteins.
```

A student looking for separation by size can choose the
[size exclusion lesson](../books/biochem/ch05/05.03.02.md) instead. Its description names
the pores in the beads and asks which molecules elute first.

## Show the lesson's scope

A fact about water gives the student little sense of the section's scope.

> Ice is less dense than liquid water because hydrogen bonds hold its molecules in an open lattice.

A preview of the discussion connects water's molecular structure to the properties it explains.

> Water's polarity and hydrogen bonds explain how it dissolves solutes, changes state, and forms
> ice. These properties help explain how water behaves in living systems.

## Review the description

- [ ] Read the card beside its neighbors. Can a student tell which page answers their question?
- [ ] Open the page. Does the first sentence add information to the title?
- [ ] Find the passage, figure, or problem that supports each promise in the preview.
