# PR #2 verification: search state and displayed output

## Scope

[Issue #1](https://github.com/kssk3/team-pr-harness-practice/issues/1) is the source of the acceptance criteria. This follow-up keeps the same scope and the same required job, `requirements-tests`. No repository settings were changed.

| Criterion | Upstream response | State | Expected rendered output |
| --- | --- | --- | --- |
| AC-1 | 200 with no matches | `empty` | 검색 결과가 없어요, no list items |
| AC-2 | 500 with no matches | `error` | 검색을 완료하지 못했어요, no list items |
| AC-3 | 200 with matches | `results` | 검색 결과, matches listed in input order |

## Evidence before the follow-up

- Original `956d309`: [required CI failed](https://github.com/kssk3/team-pr-harness-practice/actions/runs/46251686520/job/141311109221). An independent checkout of the original artifact passed 3/4 Python tests; AC-2 returned `empty` instead of `error`.
- Fix `a180644`: [required CI passed](https://github.com/kssk3/team-pr-harness-practice/actions/runs/46252087436/job/141312369411). The identical Python tests passed 4/4 in a separate replay.
- The earlier isolated WSGI experiment checked headings and list content: original 2/3, fixed 3/3, and fixed selector plus deliberately wrong heading 2/3. This was not a GitHub CI run. A separate synthetic Node 24 exercise checked the exact 24-hour cancellation boundary (2/3 → 3/3 with unchanged tests); it is not part of this search PR or GitHub CI.

## Changes and verification in this follow-up

`example/search_view.py` uses the existing selector to render an HTML fragment. Tests in `tests/test_search_view.py` inspect the rendered heading and items. The existing CI discovery command already picks them up, so no workflow change is needed.

Run from the repository root:

```sh
python -m unittest discover -s tests -v
```

Observed on Python 3.12.14:

| Revision or isolated control | Passed | What failed |
| --- | --- | --- |
| Follow-up files with the corrected selector | 7/7 | Nothing |
| Same files, but AC-2 heading deliberately replaced by the empty-state heading | 6/7 | AC-2 rendering only; the selector test still passed |
| Follow-up files with the original selector from `956d309` | 5/7 | AC-2 selector and rendering |

Only the corrected files are committed. The controls were run on temporary copies and restored before publication. See the [PR Checks tab](https://github.com/kssk3/team-pr-harness-practice/pull/2/checks) for the hosted run on the follow-up commit.

This verifies the practice renderer, not real-browser behavior or a deployed frontend. Retry, other HTTP statuses, and 500 responses with cached matches are outside the current contract. This does not measure the real team's decision wait time or interruptions to its lead.
