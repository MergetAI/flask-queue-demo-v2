# Flask merge queue comparison

Explore 20 open PRs backported from Pallets Flask onto 3.0.3. The exhibit preserves the original heads so you can inspect each change before integration. Both queues received the same commits and used the same required **Flask tests** job. The median exhibit PR changes 132.5 lines.

**[Try the live demo](https://demo.merget.ai/)** · [Download the dashboard replay](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/flask-replay-upstream-v2-r10/flask-release.zip) · [View the 20 PRs](https://github.com/MergetAI/flask-queue-demo-v2/pulls) · [Native GitHub queue recording](https://github.com/MergetAI/flask-queue-demo-github/releases/tag/native-upstream-v2)

The exhibit PRs target [main](https://github.com/MergetAI/flask-queue-demo-v2/tree/main). This documentation branch contains the seed and provenance. Each public diff includes any prerequisites needed on Flask 3.0.3. [Upstream and exhibit diff sizes](demo/upstream-provenance.json)

## Results with all 20 PRs open

| Official benchmark measure | GitHub merge queue + Codex | Merget | Merget relative to GitHub |
| --- | ---: | ---: | ---: |
| Active integration CI time | 112 s | 79 s | 29.5% less |
| Summed CI runner time | 254 runner-seconds | 79 runner-seconds | 68.9% less |
| Required integration jobs | 20 | 6 | 70% fewer |
| Conflict-fix model tokens | 292,650 | 6,662 | 97.7% fewer recorded tokens |

The counters measure model usage during this recorded run. The GitHub + Codex figure covers four responses for branch inspection, coordination and editing, through submission for local testing. Merget’s in-queue textual resolver recorded one model call. The token comparison excludes semantic finding review and CI. [Token accounting by phase](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/repair-model-tokens.json)

Both queues landed all 20 PRs. Active CI counts overlapping jobs once. Runner time adds each job’s duration. [CI jobs, commit SHAs and intervals](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/integration-ci.json)

Exhibit #21 opened twentieth and ranked fourth in Merget’s initial plan because its change was independent. Merget ran six integration batches containing 5, 5, 4, 2, 1 and 3 PRs. [Plan and landing order](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/source-prs-and-order.json) · [Frozen inputs](https://github.com/MergetAI/flask-queue-demo-v2/blob/demo-inputs/demo/frozen.json)

## Conflict resolution

Codex acted as the external operator for GitHub’s native queue. It pushed conflict fixes to PR branches outside the queue and re-enqueued the PRs. Merget resolved conflicts during queue preparation without a human editing or pushing a fix. [GitHub streaming repair](https://github.com/MergetAI/flask-queue-demo-github/pull/32) · [GitHub trusted-host repair](https://github.com/MergetAI/flask-queue-demo-github/pull/35) · [Merget resolver events](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/resolver-intervals.json)

All 20 PRs landed on Merget with zero unresolved merge conflicts. A clean install of the final Flask wheel passed 500 core tests, 32 example tests and seven consumer checks. [Clean build and runtime receipt](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/clean-flask-build-and-runtime.json)

Five completed Merget textual resolution steps were active for **18.766 seconds** in total, counting overlap once. Including the six semantic finding reviews gives **323.7 seconds** of reconstructed active repair work. Each review recorded a dismissal and made no code edits. [Repair intervals](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/reconstructed-repair-time.json) · [PR #10 stage breakdown](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/dashboard-stage-times.json)

In a separate Merget rehearsal, the streaming and routing repairs occupied **40.654 seconds** of elapsed time, including **12.390 seconds** with both active. The model requests for those repairs used **17,138 tokens**. [Rehearsal token receipt](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/merget-repair-model-usage.json) [Replay the parallel repairs and inspect their diffs](https://github.com/MergetAI/flask-queue-demo-v2/releases/tag/first-merget-upstream-v2)

[Full comparison](https://github.com/MergetAI/flask-queue-demo-v2/releases/tag/queue-comparison-upstream-v2-ci) · [Watch the side-by-side queue recording](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/flask-queue-side-by-side-v4.mp4) · [Earlier recorded cut (v3)](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/flask-queue-side-by-side-v3.mp4) · [Previous split-screen recording](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/flask-queue-side-by-side-v2.mp4) · [Archived split-screen recording](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/flask-queue-side-by-side-v1.mp4) · [Earlier comparison recording](https://github.com/MergetAI/flask-queue-demo-v2/releases/download/queue-comparison-upstream-v2-ci/github-and-merget-recorded-ci-and-conflicts.mp4)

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
