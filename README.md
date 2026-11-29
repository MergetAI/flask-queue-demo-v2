# Flask merge queue comparison

Explore [20 open pull requests](https://github.com/MergetAI/flask-queue-demo-v2/pulls) drawn from real contributions to [Pallets Flask](https://github.com/pallets/flask). Each change is backported onto Flask 3.0.3 with its upstream implementation, applicable tests, and documentation. The selection spans multiple upstream releases. The exhibit stays at the start of the experiment.

The median public PR changes **132.5 lines** (additions plus deletions). The middle two diffs change 132 and 133 lines. The smallest changes 15 and the largest changes 1,829. GitHub measures each PR against the same starting branch. Where an upstream change depends on an earlier contribution, the public diff includes that prerequisite. The [provenance manifest](demo/upstream-provenance.json) records upstream, incremental, and exhibit sizes separately.

The public PRs target [main](https://github.com/MergetAI/flask-queue-demo-v2/tree/main). This documentation branch contains the frozen inputs and the reproduction guide. The native [GitHub comparison](https://github.com/MergetAI/flask-queue-demo-github/pulls?q=is%3Apr+base%3Aupstream-v2) and the independent Merget capture use identical input commits and the same required GitHub Actions job, **Flask tests**. Integration CI and conflict resolution have separate receipts. The [completed native run and recording](https://github.com/MergetAI/flask-queue-demo-github/releases/tag/native-upstream-v2) cover 20 landings and two operator-assisted conflict repairs.

[Watch two Flask conflicts resolve concurrently](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/first-merget-upstream-v2/first-rehearsal-concurrent-resolutions.mp4) in the first recorded Merget run. All 20 PRs were open. The routing and streaming resolvers overlapped for **12.390 seconds**. The [downloadable player](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/first-merget-upstream-v2/first-rehearsal-player.zip) includes both before-and-after diffs and the observed queue snapshot. Unzip it and open `index.html` to play, pause, or inspect either repair.

## Results with all 20 PRs open

| Required integration CI | GitHub merge queue | Merget | Reduction from GitHub |
| --- | ---: | ---: | ---: |
| Active CI time | 112 s | 79 s | 33 s (29.5% less) |
| Summed runner time | 254 runner-seconds | 79 runner-seconds | 175 runner-seconds (68.9% less) |
| Required jobs | 20 | 6 | 14 jobs (70% fewer) |

Both queues landed 20 of 20 PRs and passed the same final tests. Active CI counts each second with at least one required integration job running. Summed runner time counts each job from start to completion, including jobs running concurrently. [Verify the CI intervals](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/integration-ci.json) · [Compare the recorded runs](https://github.com/MergetAI/flask-queue-demo-v2/releases/tag/queue-comparison-upstream-v2-ci) · [Watch GitHub and Merget side by side](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/github-and-merget-recorded-ci-and-conflicts.mp4) · [Inspect the PR ranking reasons](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/source-prs-and-order.json)

## Conflict resolution time

**Merget resolved the merge conflicts in this 20-PR run without a human editing or pushing a conflict fix. All 20 PRs landed with zero unresolved merge conflicts and zero failures in the clean build and test checks.** Batch landing was authorized six times and preparation was retried once. Those actions are recorded separately from writing conflict fixes. [Final tree and clean-test evidence](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/clean-flask-build-and-runtime.json)

| Repair clock | Observed time | What was timed |
| --- | ---: | --- |
| GitHub native queue + Codex as operator | **47.000 s** | From recorded conflict to published repair on each PR. The two windows lasted 34.447 s and 47.000 s and overlapped. |
| Codex operator session | **13.539 s** | One timed session in which the operator handled both PRs. |
| Merget in-queue resolver, official run | **18.766 s** | Time with at least one of five completed textual resolution steps active. Four reused a saved fix and one made a fresh model call. Six additional starts had no measured end. |
| Merget in-queue resolver, separate first rehearsal | **40.654 s** | Elapsed time for two fresh repairs covering 53.044 combined resolver-seconds, with **12.390 s** running in parallel. |

Codex was the external operator for the GitHub run. Without an external operator, GitHub’s native merge queue leaves merge conflicts unresolved. It can still land clean PRs. In this run, the queue removed the two affected PRs. Codex resolved the conflicts, pushed both commits and re-enqueued the PRs after their checks passed. On Merget, the resolver supplied the fixes during queue preparation. GitHub’s timer ends at publication and Merget’s timer covers recorded resolver work on different integration diffs. [Repair intervals](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/resolver-intervals.json) · [Native streaming repair](https://github.com/MergetAI/flask-queue-demo-github/pull/32) · [Native trusted-host repair](https://github.com/MergetAI/flask-queue-demo-github/pull/35) · [GitHub merge queue behavior](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue#failing-ci) · [Watch the two fresh repairs](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/first-merget-upstream-v2/first-rehearsal-concurrent-resolutions.mp4)

## Model tokens used for repairs

| Model usage recorded for conflict repair | Model requests | Uncached input | Cached input | Output incl. reasoning | Total tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| GitHub-side external Codex operator, both repairs | 4 | 2,856 | 289,024 | 770 | **292,650** |
| Merget, official textual resolution | 1 | 5,843 | 0 | 819 | **6,662** |
| Merget, official semantic repair | 74 | 389,127 | 2,444,601 | 22,201 | **2,855,929** |
| **Merget, both recorded repair stages** | **75** | **394,970** | **2,444,601** | **23,020** | **2,862,591** |

On the GitHub side, the tokens belong to the external Codex operator. The four responses opened both worktrees, coordinated the repair, inspected the conflicts and submitted both edits for testing. The operator reused a long cached context. Merget’s four saved textual fixes required no new model request. Its separate semantic repair stage is included in the total. Each row counts cached input once and includes reasoning in output. The two systems performed different repair work. [Token breakdown and source receipts](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/repair-model-tokens.json)

## Verify the landed Flask build

The final Merget checkout compiled and produced a source distribution and wheel. In a new Python 3.12 environment, the installed wheel passed 498 core tests and 32 example tests with the benchmark dependency lock. Two optional greenlet tests were skipped. With greenlet installed in another clean environment, all 500 core tests passed. A separate consumer application exercised seven HTTP, context, resource-loading and CLI checks. The public native commit plus the published final-tree patch reproduced the same source distribution and wheel byte-for-byte. [Clean build, tests and runtime evidence](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/clean-flask-build-and-runtime.json)

## Workload

| Exhibit PR | Upstream Flask change | Additions | Deletions |
| --- | --- | ---: | ---: |
| [#1](https://github.com/MergetAI/flask-queue-demo-v2/pull/1/files) | [Provide a configuration option to control automatic option responses](https://github.com/pallets/flask/pull/5496) | 14 | 1 |
| [#2](https://github.com/MergetAI/flask-queue-demo-v2/pull/2/files) | [add SESSION_COOKIE_PARTITIONED config](https://github.com/pallets/flask/pull/5499) | 34 | 0 |
| [#3](https://github.com/MergetAI/flask-queue-demo-v2/pull/3/files) | [Add encoding parameter to open resource](https://github.com/pallets/flask/pull/5526) | 81 | 52 |
| [#4](https://github.com/MergetAI/flask-queue-demo-v2/pull/4/files) | [fix pyright type errors](https://github.com/pallets/flask/pull/5620) | 101 | 69 |
| [#6](https://github.com/MergetAI/flask-queue-demo-v2/pull/6/files) | [add config and docs for limits](https://github.com/pallets/flask/pull/5626) | 231 | 33 |
| [#7](https://github.com/MergetAI/flask-queue-demo-v2/pull/7/files) | [fix example and tutorial compatibility and update metadata](https://github.com/pallets/flask/pull/5627) | 21 | 5 |
| [#8](https://github.com/MergetAI/flask-queue-demo-v2/pull/8/files) | [update env file precedence](https://github.com/pallets/flask/pull/5630) | 90 | 47 |
| [#9](https://github.com/MergetAI/flask-queue-demo-v2/pull/9/files) | [enable secret key rotation](https://github.com/pallets/flask/pull/5632) | 155 | 75 |
| [#10](https://github.com/MergetAI/flask-queue-demo-v2/pull/10/files) | [setting `SERVER_NAME` does not restrict routing for both `subdomain_matching` and `host_matching`](https://github.com/pallets/flask/pull/5634) | 98 | 43 |
| [#11](https://github.com/MergetAI/flask-queue-demo-v2/pull/11/files) | [support call template_filter without parens](https://github.com/pallets/flask/pull/5736) | 410 | 112 |
| [#12](https://github.com/MergetAI/flask-queue-demo-v2/pull/12/files) | [push preserved contexts in correct order](https://github.com/pallets/flask/pull/5797) | 14 | 23 |
| [#13](https://github.com/MergetAI/flask-queue-demo-v2/pull/13/files) | [refactor stream_with_context for async views](https://github.com/pallets/flask/pull/5799) | 77 | 55 |
| [#14](https://github.com/MergetAI/flask-queue-demo-v2/pull/14/files) | [merge app and request context](https://github.com/pallets/flask/pull/5812) | 804 | 1025 |
| [#15](https://github.com/MergetAI/flask-queue-demo-v2/pull/15/files) | [add `app.query` route decorator](https://github.com/pallets/flask/pull/6133) | 14 | 2 |
| [#16](https://github.com/MergetAI/flask-queue-demo-v2/pull/16/files) | [configure and check `request.trusted_hosts`](https://github.com/pallets/flask/pull/5637) | 41 | 0 |
| [#17](https://github.com/MergetAI/flask-queue-demo-v2/pull/17/files) | [document using gevent for async](https://github.com/pallets/flask/pull/5900) | 168 | 142 |
| [#18](https://github.com/MergetAI/flask-queue-demo-v2/pull/18/files) | [fix provide_automatic_options override](https://github.com/pallets/flask/pull/5917) | 108 | 85 |
| [#19](https://github.com/MergetAI/flask-queue-demo-v2/pull/19/files) | [Fix `.partition(":")` usage on potential IPv6 addresses](https://github.com/pallets/flask/pull/6096) | 23 | 5 |
| [#20](https://github.com/MergetAI/flask-queue-demo-v2/pull/20/files) | [Replace the use of private `monkeypatch` fixture API](https://github.com/pallets/flask/pull/6095) | 17 | 34 |
| [#21](https://github.com/MergetAI/flask-queue-demo-v2/pull/21/files) | [better type checking during deprecation](https://github.com/pallets/flask/pull/5700) | 14 | 13 |

## Reproduce the inputs

The [seed release](https://github.com/MergetAI/flask-queue-demo-v2/releases/tag/upstream-workload-v2) contains the license, 20 original upstream diffs, the Git bundle, a portable seed script and a patch-only reconstruction path. The [frozen manifest](demo/frozen.json) matches the opening order, branch names, head SHAs and assigned PR numbers in the exhibit and the public GitHub comparison. The reviewed Merget evidence uses the same exhibit PR numbers. Each upstream release note that needed backporting is preserved in its own file under `changes/upstream/` to avoid artificial single-line changelog conflicts.

To check the exhibit against its opening observation after at least 24 hours, run this from the documentation branch:

```sh
python3 demo/check-exhibit.py demo/frozen.json /tmp/flask-exhibit-observation.json --after-day demo/opening-observation.json
```

Flask and its documentation are distributed under the [Pallets Flask license](LICENSE.txt). [Original Flask README](README-Flask.md)
