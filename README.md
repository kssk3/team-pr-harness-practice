# From a team note to a required PR check

Use a single issue to carry a feature owner's decisions through implementation and review. This starter includes a small Python exercise and a portable GitHub issue form and PR template. The only service used is GitHub. The exercise uses the Python standard library.

[Open the interactive A/B/C test comparison for PR #3](https://kssk3.github.io/team-pr-harness-practice/) to see which tests caught the duplicate-removal bug, why the merge was blocked, and how all nine tests passed on `main` after the fix.

## 1. Set up a practice repository once

1. Extract the ZIP. Copy the **contents** of its top-level folder, including the hidden `.github/` directory, to the root of a new GitHub repository. Publish that starting point to the default branch. For the walkthrough use `main`, enable Issues and GitHub Actions, and use Python 3.12 locally if available.
2. Get a successful baseline run. A push to `main` runs the included workflow. Alternatively, open a small documentation-only PR and wait for its check. Confirm **requirements-tests** succeeds. GitHub requires a recent successful run to select the check.
3. In **Settings → Branches**, edit the rule for the actual PR target or add a classic branch protection rule for it. Select **Require a pull request before merging** and **Require status checks to pass before merging**. Search for and select the exact check **requirements-tests** from GitHub Actions. Save. If your team uses rulesets, add the equivalent requirements to the active ruleset for that branch. Use a contributor without bypass privileges for the exercise, or apply the rule to bypass-capable actors as appropriate.
4. The admin or a role allowed to edit repository rules performs step 3. Classic protection is available for public repositories on GitHub Free and for private repositories on supported paid plans. If you only have repository write access, share the target branch and check name with the admin. A red check alone does not establish that merges are blocked. [Branch settings](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule) · [Required check troubleshooting](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)

## 2. Let the owner create the issue

Read the [sample team note](examples/team-note.md). The feature owner opens **Issues → New issue**, selects the feature form, assigns the real owner and fills in decisions, observable outcomes, open questions and evidence. See the [filled example](examples/issue.md). Use the resulting issue number in the PR. Keep a proposed retry button open until someone agrees to it.

For another feature, a short note you can share in the repository is sufficient. An optional prompt for drafting an issue by hand or with a local assistant is below.

> Extract agreements, open questions and who can decide them. Write one acceptance example per agreed outcome, with input and observable result. Preserve ambiguities. Leave the implementation to the developer. Return an issue draft for the feature owner to verify.

## 3. Open a failing exercise PR

From the repository root in a local clone with a clean `main`, run the following in a POSIX shell. Substitute `python3` for `python` if needed. The first run shows the existing behavior. Copying the new acceptance tests into the suite activates the new issue's contract.

```sh
git switch -c feature/search-state
python -m unittest discover -s tests -v
cp exercise/test_search_contract.py.txt tests/test_search_contract.py
python -m unittest discover -s tests -v
```

The second command that runs the tests should exit with a failure for **AC-2**. The existing implementation returns `empty` for a 500 response with no items. The issue expects `error`.

```sh
git add tests/test_search_contract.py
git commit -m "Capture the search-state acceptance criteria"
git push -u origin feature/search-state
```

Open a regular PR targeting the protected branch. Fill in the PR template and enter the real issue number. Use `Closes #123` for a default-branch PR, replacing the number. For other target branches, use the issue URL for traceability. In the PR's checks, open **requirements-tests**, find the AC-2 failure, and check the merge box for the blocking required check. Capture its link or screenshot for the owner. [Linking issues and PRs](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

## 4. Implement by hand on the same branch

Open [the starter function](example/search.py). Trace which inputs differ between AC-1 and AC-2. Edit the function yourself, leaving the agreed test expectations intact. Rerun the same command, then push your change to the same PR.

```sh
python -m unittest discover -s tests -v
git add example/search.py
git commit -m "Distinguish a search error from an empty result"
git push
```

Check that the new commit's run passes, all three acceptance cases were executed, and the merge box no longer lists **requirements-tests** as blocking. Other team gates may still apply. The teammate reviewing the PR compares the issue with the test inputs and expected outputs. Once merged, the activated tests continue to run on subsequent PRs.

## 5. Reuse in an existing project

| Reuse | Adapt to your repository |
| --- | --- |
| Feature issue form | Add the form under `.github/ISSUE_TEMPLATE/` on the default branch. Use the real domain owner and the team's own examples. |
| PR template | Merge the acceptance/evidence fields into the existing template. Keep the real issue link, CI result and reviewer decision visible. |
| Requirement tests | Write tests against your real public function, API, UI or job. Connect each criterion to a test, and run them with the project's usual command. The `example/`, `exercise/` and `tests/` directories in this ZIP are for the walkthrough. |
| PR check | If the repository already has CI, include the tests in its existing PR job and require that check on the real PR target. Otherwise adapt the workflow's runtime, dependency installation, test command and branch names. Keep the required job name unique and the job running on every applicable PR. |
| Decision and review | The feature owner records the agreed behavior and tags the person who can answer open questions. A domain peer compares the issue with the tests. Escalate cross-domain decisions to their owners. If the agreement changes, update the issue and affected tests together. |

An issue edit does not generate or activate tests on its own. The owner and reviewer establish the link between the agreement and the assertions. CI enforces the assertions present in the PR. Where appearance matters, add a preview or screenshot to the PR. A passing state-selection test gives evidence about state selection only.
