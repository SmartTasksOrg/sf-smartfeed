# sf-smartfeed — distill the firehose — a tight brief of only what moves your work

**Rank, dedupe and cap a flood of signals into a short brief you'll actually read.**

```
pip install sf-smartfeed        # one command · imports out of the box
```

Keywords: information overload · signal vs noise · news distillation · feed deduplication · alert fatigue · brief generation · prioritization.

🏛 **Maps to:** NIST AI RMF MEASURE — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartfeed** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** none declared yet.

```mermaid
flowchart TD
  sf_smartfeed([sf-smartfeed]):::self
  fam([SmartTasks / IAIso family]) -.composes with.- sf_smartfeed
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- You're **drowning in alerts/feeds/updates** and miss the few that matter.
- The same story **shows up five times** from five sources.
- You want a **short, ranked brief**, not an endless scroll.
- **Alert fatigue** means you've started ignoring the feed entirely.

## 👥 Who this is for

Anyone with more inbound than they can read — analysts, on-call, execs, researchers.

## ⚠️  The problem

Volume is not information. A feed that shows everything shows nothing — the signal that mattered is buried under four duplicates of the one that didn't.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| duplicate stories | noise | ✕ repeated |
| low-signal items on top | prioritization | ✕ buried |
| unbounded list | attention | ✕ ignored |

## ✅  The solution

```python
from sf_smartfeed.core import distill, Signal
brief = distill(top=5, items=[Signal("wire", 0.9, title="Outage"), ...])
# brief.items (ranked, deduped, capped) + brief.dedup_ratio
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| your signals | `distill(top=N, items=[Signal(...)])` |
| a relevance floor | `min_score=…` |
| near-duplicate titles | `title_similarity=…` collapses them |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ distill() ranks, dedupes and caps into a Brief
 ✓ symptom tests pass — real distill() dropping duplicates
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| verify what you act on | **sf-smartcheck** |
| score what matters | **sf-smartmoat** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
