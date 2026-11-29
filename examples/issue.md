# Distinguish empty search results from a server failure

This is a filled example for the feature issue form. In a real repository, the feature owner opens the issue and uses actual account names and links.

**Owner and decision scope.** Minjae owns search-state selection. Seoyun verifies the two easily confused cases. Harin is consulted if the shared screen design changes.

**Context and agreement.** A server failure currently looks like a successful search with zero matches. Reuse the three existing screen states. The exercise models the state supplied to the view as a string. [Team conversation](team-note.md)

| ID | Given | When | Observable outcome |
| --- | --- | --- | --- |
| AC-1 | HTTP 200 and an empty list | The view selects its state | Return `empty` so the empty state is shown. |
| AC-2 | HTTP 500 and an empty list | The view selects its state | Return `error` so the error state is shown. |
| AC-3 | HTTP 200 and a list with a match | The view selects its state | Return `results` so the results list is shown. |

**Open question.** Harin and Minjae can propose a retry button in a later issue. Other response codes and visual redesign are outside this exercise.

**Evidence for the PR.** Link this issue, identify each acceptance test, and attach the failing and corrected PR check links. In a UI project, also attach a screenshot or preview for each changed visual state. The Python exercise checks the selected state at the view boundary.
