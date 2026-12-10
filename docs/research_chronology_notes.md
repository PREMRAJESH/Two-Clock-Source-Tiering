# Two-Clock Source Tiering: Comprehensive Chronological Research Notes
**Author:** Prem Sargara  
**Collaborator & Baseline Originator:** Viveka Mohan Das  
**Research Period:** 15 August 2026 – 26 October 2026  
**Document Classification:** Master Study & Project Chronology Notes  
**Repository:** `two-clock-source-tiering`

---

## Executive Summary & Narrative Arc

This document compiles the complete, end-to-end scientific journey of the **Source-Tiering Research Project**, continuing seamlessly from the initial handwritten research notes begun on **15 August 2026**.

The investigation began as an empirical inquiry into whether weighting news publications by authority alters the established finding that **public news coverage precedes AI perception** for novel technologies. Along the journey, a catastrophic methodological vulnerability was discovered through metamorphic testing, openly investigated, and transformed into the paper's primary methodological contribution: **the $(1,1,1)$ Identity Diagnostic** and **formal proof of Single-Week Impulse Truncation**.

```mermaid
graph TD
    A["15 Aug 2026: Project Inception<br/>Question: Does source authority strengthen the 28/33 signal?"] --> B["Aug–Sep 2026: Tier Engineering<br/>M(d) = ln(Breadth x Volume + 1)<br/>Jenks Partition into 3 Tiers (1,239 domains)"]
    B --> C["Sep 2026: Baseline Exact Reproduction<br/>Verified 28/33 (84.8%), +83d median, p=6.62e-05"]
    C --> D["Late Sep 2026: Weighted Execution<br/>All 16 weight sweeps yield 13/33 (-51d)<br/>Initial misinterpretation: 'Diffuse Ingestion Hypothesis'"]
    D --> E["05 Oct 2026: Viveka's Decisive Question<br/>'What happens when weights are (1,1,1)?'<br/>Result: 13/33 instead of 28/33 -> SYSTEM FAILURE"]
    E --> F["05–07 Oct 2026: Root Cause Diagnosis<br/>apply_weights.py zero-filled 130 weeks<br/>Ramp collapsed to Peak Week (Proposition 1)"]
    F --> G["07–15 Oct 2026: Scientific Integrity & Triage<br/>Formal Withdrawal Notice + WITHDRAWN=True guards<br/>Pivot from Option A to Option C (Diagnostic Methods Paper)"]
    G --> H["Late Oct 2026: Final Manuscript & Defense<br/>1,239 domains, 5 Design Principles, Metamorphic Assertion"]
```

---

## Phase 1: Inception & Problem Formulation (15 August 2026)

*(Continuing and formalizing the notebook entry of 15 August 2026)*

### 1.1 The Baseline Finding: Viveka Mohan Das's Two-Clock Model
In modern artificial intelligence, language models (LLMs) acquire world knowledge by ingesting vast corpora from the public web. A foundational question in AI epistemic tracking is:
> **Question:** When a breakthrough technology or AI entity emerges, what happens first—does mainstream news coverage take off on the public web, or do AI models internally acquire robust perception of the technology first?

In her foundational study, **Viveka Mohan Das** formalized the **Two-Clock Model**:
- **Clock 1 ($S(t)$): Structural Web Inception:** When the entity first physically existed on the web (domain registration, GitHub repository initialization, or first Internet Archive Wayback snapshot).
- **Clock 2 ($P(t)$): AI Perception:** What frontier LLMs know about the entity across a standardized 5-tier perception rubric ($0 = \text{Hallucination}$ to $4 = \text{Robust Identification}$) tested across a dated ladder of model checkpoints:
  - `gpt-4-0613` (Cutoff: Sep 2021)
  - `gpt-4o-2024-05-13` (Cutoff: Oct 2023)
  - `gpt-4o-2024-11-20` (Cutoff: Oct 2023)
  - `gpt-4.1-2025-04-14` (Cutoff: Jun 2024)
  - `gpt-5.2` (Cutoff: Jun 2025)
- **Clock 3 ($C(t)$): Citation Volume:** Longitudinal weekly volume of news articles mentioning the entity, captured via GDELT `TimelineVolRaw`.

#### The Two Key Temporal Landmarks
1. **Perception Onset ($t_{\text{onset}}$):** The earliest model cutoff date where the AI achieves score $P \ge 3$.
2. **Citation Ramp ($t_{\text{ramp}}$):** The earliest week where weekly news volume reaches 10% of the entity's lifetime peak, subject to an absolute floor:
   $$t_{\text{ramp}} = \min \left\{ t \;\middle|\; C(t) \ge \max(0.10 \times \max_{t'} C(t'), 3) \right\}$$
3. **Lead Time ($\Delta t$):**
   $$\Delta t = t_{\text{onset}} - t_{\text{ramp}}$$
   - $\Delta t > 0$: **News ramp preceded AI onset** (concordant).
   - $\Delta t < 0$: AI learned before news ramped (discordant).

#### Baseline Results
Across **50 tracked entities**, 17 were excluded (10 failed disambiguation/precision audits; 7 never reached onset score 3). In the remaining **33 testable entities**:
- **28 out of 33 entities (84.8%)** exhibited news ramp preceding AI onset ($\Delta t > 0$).
- **Median Lead Time:** $+83$ days.
- **Two-sided Exact Sign Test:** $p = 6.62 \times 10^{-5}$.

---

### 1.2 The Limitation Identified by Prem Sargara
In Viveka's baseline model, the raw weekly citation metric $C(t)$ is calculated via uniform counting:
$$C(t) = \sum_{a \in \mathcal{A}(t)} 1$$
Every article $a$ is treated with identical weight ($+1$). Consequently:
- A multi-month investigative report or technical review from *Wired*, *The New York Times*, or *TechCrunch* carries the exact same mathematical weight as an auto-generated, copy-pasted 30-word press release published on an obscure regional aggregator.

### 1.3 The Research Question & Competing Hypotheses
Prem proposed introducing an **empirical source-tier weighting function**:
$$C_{\mathbf{w}}(t) = w_1 C_1(t) + w_2 C_2(t) + w_3 C_3(t) = \mathbf{w}^T \mathbf{C}(t)$$
Where $w_1 \ge w_2 \ge w_3$.

Three competing hypotheses were formulated:
1. **Institutional Hypothesis ($H_{\text{Inst}}$):** Frontier AI labs clean and filter web training data, favoring high-reputation domains. Down-weighting spam and long-tail noise will sharpen the temporal signal, increasing concordance and statistical significance.
2. **Diffuse Ingestion Hypothesis ($H_{\text{Diff}}$):** AI training crawlers ingest uncurated long-tail blogs and niche forums months before institutional newsrooms cover a technology. Down-weighting Tier 3 will weaken the precedence signal.
3. **Null Hypothesis ($H_0$):** Source authority weighting does not materially alter the timing of citation ramps relative to AI perception onset.

---

## Phase 2: Tier Engineering & Methodological Architecture (16 Aug – 10 Sep 2026)

### 2.1 The Operational Metric: Coverage Prominence $M(d)$
To adhere to the requirement of 100% open reproducibility without relying on proprietary, black-box paywalled metrics (e.g., Moz Domain Authority, NewsGuard, Ahrefs), Prem designed a data-driven metric based purely on observed behavior in the GDELT harvest:

$$M(d) = \ln\bigl(\text{Breadth}(d) \times \text{Volume}(d) + 1\bigr)$$
- **$\text{Breadth}(d) \in [1, 50]$:** The distinct count of tracked technology entities domain $d$ covered. Generalist technology newsrooms cover dozens of entities; one-off blogs cover 1.
- **$\text{Volume}(d)$:** Total count of harvested articles published by domain $d$ across all tracked entities.
- **Natural Logarithm ($\ln$):** Compresses the extreme heavy-tailed power-law distribution of web publishing.
- **Pseudocount ($+1$):** Guarantees $M(d) \ge 0$.

> **Critical Construct Distinction:** $M(d)$ measures **coverage prominence within the observed corpus**, not absolute journalistic truthfulness or editorial integrity.

### 2.2 Unsupervised Partitioning via Jenks Natural Breaks
To avoid arbitrary human thresholds, the scalar values $M(d)$ were partitioned into three tiers using **Jenks natural breaks optimization (Fisher-Jenks)**:
$$\text{Minimize} \quad \text{SDAM} = \sum_{k=1}^3 \sum_{i \in \text{Tier}_k} (M_i - \bar{M}_k)^2$$
The optimization achieved a **Goodness of Variance Fit (GVF)** of **0.8729** (substantially exceeding the standard 0.70 threshold):
$$\text{GVF} = 1 - \frac{\text{SDAM}}{\text{SDCM}} = 0.8729$$

#### Final Empirical Tiers (1,239 Total Domains)
| Tier | Mathematical Cutoff | Integer Product ($\text{Breadth} \times \text{Volume}$) | Domains | Share | Archetypal Domains |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Tier 1 (Institutional)** | $M \ge 3.0445$ | $\ge 21$ | **196** | 15.8% | *TechCrunch, Wired, Yahoo Finance, Economic Times, Neowin* |
| **Tier 2 (Specialist/Regional)** | $1.3863 \le M < 3.0445$ | $4 \text{ to } 20$ | **445** | 35.9% | *SiliconANGLE, Proactive Investors, NBC regional affiliates* |
| **Tier 3 (Long-Tail Blogs)** | $M < 1.3863$ | $\le 3$ | **598** | 48.3% | *Jamaica Gleaner, niche personal blogs, local aggregators* |

---

## Phase 3: Exact Baseline Reproduction & Infrastructure Integrity (11–24 Sep 2026)

Before evaluating source weighting, Prem engineered `scripts/reproduce_baseline.py` to independently verify Viveka's published findings using the 12 frozen input files deposited on Zenodo.

### 3.1 Resolving Silent Data Hazards
During reproduction, four critical data bugs were diagnosed and corrected:
1. **`self_ref_openai` Leak:** An unrelated filter flag was silently dropping OpenAI models (GPT-4, GPT-4o, Sora, Operator). Prem removed this filter.
2. **Name Normalization Bridge:** Entity names in perception files differed slightly from citation files (`"Cursor (the AI code editor)"` vs. `"Cursor"`). A join had silently dropped 14 entities. Prem built a normalization map, restoring the full 33 testable cohort.
3. **Port Number Collision:** Uncleaned URLs containing `:443` were causing `asiaone.com:443` and `asiaone.com` to count as separate domains. Prem created `normalize_domain()`.
4. **Deterministic Audits:** Standardized contrast-week sampling using fixed random seed `20260708`.

### 3.2 Perfect Bit-for-Bit Reproduction
Running `python scripts/reproduce_baseline.py` confirmed:
- **Testable Entities:** Exactly 33.
- **Ramp Precedes Onset:** Exactly **28 / 33 (84.8%)**.
- **Median Lead:** Exactly **$+83$ days**.
- **Two-Sided Exact Sign Test:** Exactly **$p = 6.62 \times 10^{-5}$**.
- **Floor Invariance:** Floor 3 and Floor 5 produced identical outcomes.
- **Consensus Multi-Run Cohort:** **27 / 32 (84.4%)**, median $+89$ days, $p = 1.13 \times 10^{-4}$.

This proved that the baseline pipeline and execution environment were mathematically sound.

---

## Phase 4: The Weighted Execution & The Illusory "Discovery" (25 Sep – 04 Oct 2026)

### 4.1 The Empirical Shock
Prem implemented `scripts/apply_weights.py` and executed the weighted pipeline across 16 parameter configurations:
- Continuous weights: $\mathbf{w} \in \{[1.0, 0.5, 0.25], [1.0, 0.3, 0.1], \dots\}$
- Binary filters: Tier 1 only ($\mathbf{w} = [1, 0, 0]$), Tiers 1+2 ($\mathbf{w} = [1, 1, 0]$)

The resulting numbers appeared staggering:
- **Concordance collapsed:** From $28/33$ down to **$13 / 33$ (39.4%)**.
- **Median Lead Time inverted:** From $+83$ days to **$-51$ days** (AI now appeared to lead news by nearly two months!).
- **Significance vanished:** $p = 0.296$.

### 4.2 The Dangerous Invariance & The False Narrative
Most strikingly, across **all 16 weight configurations**, the output did not move by a single day or a single entity:
- Every sweep produced identically $13/33$, $-51$ days, and $p = 0.296$.

Prem initially interpreted this invariance as a profound scientific breakthrough:
> *"The Diffuse Ingestion Hypothesis is confirmed! When we down-weight long-tail news, the news-leads-AI signal collapses. AI models must be ingesting niche web knowledge long before mainstream outlets report on it!"*

Drafts were written embedding this finding into the manuscript.

---

## Phase 5: The Turning Point — Metamorphic Audit & Bug Revelation (05 October 2026)

### 5.1 Viveka Mohan Das's Decisive Question
On **5 October 2026**, Viveka reviewed the draft and noticed suspicious timing: for several prominent entities (Cursor, Sora, ElevenLabs, Ollama), the weighted ramp dates matched their single busiest news week.

She asked the decisive falsification question:
> **"If all three tiers receive equal weight ($\mathbf{w} = [1, 1, 1]$), you are mathematically just adding raw counts back together. Does your weighted pipeline reproduce the raw baseline of 28/33?"**

### 5.2 The $(1,1,1)$ Identity Test Failure
Prem immediately implemented `check_weights_111_equivalence()` in `reproduce_baseline.py` and executed it:

```text
WEIGHTS (1, 1, 1) REPRODUCTION CHECK:
  Total entity-weeks in dataset:         6570
  Weeks with nonzero raw mentions:        5102 (full longitudinal timeline)
  Weeks with nonzero harvested articles:  50 (exactly 1 peak week per entity)
  Entity-week count mismatches:          5077 / 6570 (77.3%)

  Testable entities evaluated:           33
  Entities where (1,1,1) ramp == raw:    11 / 33 (33.3%)
  Entities where (1,1,1) ramp != raw:    22 / 33 (66.7%)

  Raw baseline precedence:               28 / 33 (84.8%), median: +83d
  (1, 1, 1) weighted precedence:         13 / 33 (39.4%), median: -51d, p = 0.296

  VERDICT: COMPLETE PIPELINE FAILURE
```
Under unit weights $\mathbf{w} = [1, 1, 1]$, the pipeline failed to recover the raw baseline, outputting the broken $13/33$ result. The entire finding was an artifact.

---

### 5.3 Root-Cause Autopsy: Single-Week Impulse Truncation
Investigation into `apply_weights.py` (lines 197–227) uncovered the silent flaw:
```python
# THE SILENT BUG:
weekly_weighted_count = wa.get("weighted_count", 0.0)
```
1. **Harvest Limitation:** Because GDELT API endpoints enforce aggressive rate-limits and HTTP timeouts, article-level domain harvesting was executed **only for each entity's single peak citation week**.
2. **Silent Zero-Fill:** For the remaining 130 weeks of each entity's timeline, `wa.get()` returned `0.0`.
3. **Timeline Destruction:** Out of 6,570 entity-week cells across the 50 entities, 5,102 had real news coverage in the raw data. The script replaced 5,052 active news weeks with exact zeros, turning a rich time series into an isolated single spike (a Kronecker delta impulse).

---

### 5.4 Mathematical Formalization: Proposition 1 (Ramp Collapse)

Prem derived the mathematical proof explaining why the pipeline produced identical results across all 16 parameter sweeps:

#### Proposition 1 (Ramp Collapse)
Let $C_{\text{obs}}(t)$ be an observed time series observed at only a single temporal index $t_{\text{peak}}$ with non-zero mass $\kappa > 0$, such that:
$$C_{\text{obs}}(t) = \begin{cases} \kappa, & t = t_{\text{peak}} \\ 0, & t \ne t_{\text{peak}} \end{cases}$$
Subject to ramp threshold parameters $\theta \in (0, 1]$ and floor $\lambda > 0$:
$$\text{Threshold} = \max(\theta \cdot \max_{t'} C_{\text{obs}}(t'), \lambda) = \max(\theta \kappa, \lambda)$$

1. For any unharvested week $t \ne t_{\text{peak}}$, $C_{\text{obs}}(t) = 0 < \lambda$. Thus, no unharvested week can ever satisfy the ramp condition.
2. At the peak week $t = t_{\text{peak}}$, the series maximum is $\kappa$. Since $\theta \le 1$, $\theta \kappa \le \kappa$ always holds.
3. Therefore, provided the weighted peak satisfies $\kappa \ge \lambda$, $t_{\text{peak}}$ is the **first and only** temporal index that satisfies the ramp criterion:
   $$t_{\text{ramp}} \equiv t_{\text{peak}}$$

#### Corollary 1 (Weight Invariance)
Applying arbitrary tier weights $\mathbf{w} = [w_1, w_2, w_3]$ scales the amplitude $\kappa \to \mathbf{w}^T \mathbf{c}$, but **cannot alter the temporal index of the peak**. Therefore, for any non-trivial weight vector where $\mathbf{w}^T \mathbf{c} \ge \lambda$:
$$t_{\text{ramp}}(\mathbf{w}) = t_{\text{peak}} \quad \forall \mathbf{w}$$

This explained the mystery:
- All 16 weight sweeps gave identical results because **the weights only scaled the height of the spike, never its position**.
- The pipeline was not evaluating *"Did news ramp before AI onset?"*
- It was evaluating *"Did the entity's peak media frenzy occur before AI onset?"*
- For breakthrough technologies, viral media peaks occur months *after* technical deployment. Thus, $\Delta t = t_{\text{onset}} - t_{\text{peak}}$ became heavily negative (e.g., Cursor flipped from $+48\text{d}$ to $-379\text{d}$; ElevenLabs from $+244\text{d}$ to $-771\text{d}$).

---

## Phase 6: Scientific Integrity & Strategic Recovery (05–15 October 2026)

### 6.1 The Standard of Scientific Integrity
Rather than hiding the error, adjusting parameters, or quietly rewriting history, Prem and Viveka executed a textbook recovery of open science:
1. **Formal Withdrawal Notice (`docs/withdrawal_notice_2026-10-05.md`):** Formally withdrew the $13/33$ and $12/32$ numbers, all 16-cell sweeps, and the *Diffuse Ingestion Hypothesis*.
2. **Immutable Git History:** No commits were rebased, deleted, or squashed.
3. **Execution Guards in Code:** Injected active guards at the top of all four weighted analysis scripts:
   ```python
   WITHDRAWN = True
   if WITHDRAWN and not FORCE_RERUN:
       sys.exit("ERROR: This analysis is formally WITHDRAWN. Use --force-rerun to override.")
   ```
4. **Advisory Warning Banners:** Non-destructive warning banners were prepended to all historical documentation.

### 6.2 Strategic Pivot: Option A vs. Option C
- **Option A (Full Re-harvest):** Query GDELT ArtList for all 131 weeks across 50 entities ($>6,550$ requests). Deemed infeasible due to severe rate-limiting, IP blocking, and potential historical GDELT archive gaps.
- **Option C (Methodological Diagnostic Paper):** Preserve peak-week data as a descriptive baseline, formalize the failure autopsy, and publish the $(1,1,1)$ Identity Diagnostic as a novel contribution to time-series methodology.

Viveka and Prem selected **Option C**.

---

## Phase 7: The 35-Point Peer Review Triage (11–15 October 2026)

Viveka submitted a detailed 35-point review of the draft. Prem triaged the feedback:
- **Items 1–3:** The $(1,1,1)$ Identity Failure $\to$ Fully resolved via root-cause autopsy and Proposition 1.
- **Items 4, 7, 8, 21, 29, 30:** Classified as **Moot** because they targeted sensitivity tables or text that were completely withdrawn.
- **26 Remaining Items:** Fully addressed across code, documentation, and manuscript text:
  - *Item 9 (Zenodo DOIs):* Verified Concept DOI vs. Version DOI.
  - *Item 16 (Cursor Launch Timing):* Verified that all entities have a uniform observation window starting 30 days prior to launch.
  - *Item 18 (250-Article Cap):* Proved that truncation in peak-week harvests only affected two testable entities (GPT-4 and GPT-4o) and did not alter their onset qualification.
  - *Item 35 (Dead URLs in Precision Audit):* Conducted a sensitivity analysis proving that whether dead links are excluded or marked negative, the precision audit pass/fail verdicts remain 100% stable.

---

## Phase 8: Final Manuscript Contributions & Design Principles (Late October 2026)

### 8.1 The Five Scholarly Contributions (C1–C5)
1. **C1 (Data-Driven Tiering Metric):** Developed $M(d) = \ln(\text{Breadth} \times \text{Volume} + 1)$ and an unsupervised Jenks classification partitioning 1,239 domains ($\text{GVF} = 0.8729$).
2. **C2 (Empirical Audits):** Conducted qualitative syndication audits and documented that geographic publication lag between origin countries and global media is negligible ($\text{median} = 0\text{ days}$).
3. **C3 (Independent Exact Reproduction):** Validated the Two-Clock Model baseline bit-for-bit ($28/33$, $+83\text{d}$, $p = 6.62 \times 10^{-5}$).
4. **C4 (Diagnosis of Impulse Truncation):** Formulated Proposition 1 and Corollary 1, proving that single-week harvesting collapses any ramp-detection metric to the peak week.
5. **C5 (The $(1,1,1)$ Diagnostic & Design Principles):** Formalized a universal metamorphic testing framework for weighted temporal series.

### 8.2 Five Methodological Design Principles for Future Research
1. **Principle 1 (Harvest Full Timelines):** Never replace missing temporal data with zero. If complete temporal harvesting is infeasible, treat unobserved periods as formally censored.
2. **Principle 2 (Impulse-Resistant Thresholds):** Replace maximum-based ramp thresholds with high percentiles (e.g., 95th percentile, winsorizing) to prevent isolated spikes from dominating time-series baselines:
   $$C_{\text{threshold}} = \max\bigl(\theta \cdot q_{95}(C), \lambda\bigr)$$
3. **Principle 3 (Mandatory Metamorphic Unit Invariance):** Always execute the $(1,1,1)$ Identity Assertion:
   $$\mathbf{w} = [1, 1, 1] \implies C_{\mathbf{w}}(t) \equiv C_{\text{raw}}(t) \quad \forall t$$
4. **Principle 4 (Leave-One-Entity-Out Tier Stability):** Validate that domain tier assignments do not depend on individual high-volume entities.
5. **Principle 5 (Pre-Aggregation Editorial Deduplication):** Deduplicate syndicated wire stories (e.g., using MinHash / LSH) before computing publication volumes.

---

## Phase 9: Oral Defence Quick-Reference & Concept Mastery

| Question | Examiner's Hidden Test | Prem's Flawless Answer |
| :--- | :--- | :--- |
| **"Does your paper prove that source authority matters?"** | Testing honesty and scope. | *"No. The weighted analysis was invalidated by single-week impulse truncation and withdrawn. Our paper provides the tiering taxonomy, an exact baseline reproduction, the failure proof, and the diagnostic to test future implementations."* |
| **"Isn't your metric $M(d)$ just a popularity score?"** | Construct validity. | *"Yes, operationally. It measures observed coverage prominence within this corpus, not journalistic credibility. We used it because it is 100% reproducible without proprietary paywalled databases."* |
| **"Why did all 16 weight sweeps give the exact same number?"** | Testing mathematical understanding of Proposition 1. | *"Because all weeks except the peak were zero-filled. Under our ramp definition, the peak week was the only week that could ever qualify. Changing weights scaled the spike's height, but never moved its date."* |
| **"What does a passing $(1,1,1)$ test prove?"** | Necessary vs. sufficient logic. | *"It is a necessary falsification check, not a sufficient proof of validity. Passing confirms mathematical consistency at the unit vector, but does not prove the tier boundaries or weights are optimal."* |
| **"Why use a sign test instead of a paired t-test on lead times?"** | Statistical design rationale. | *"Our perception ladder has only 5 checkpoints months apart. The onset timestamps are discrete and coarse. A non-parametric sign test relies only on direction (precedence), making it far more robust than parametric tests on lead magnitudes."* |

---

## Chronological Milestone Log

| Date | Milestone Event | Primary Artifact |
| :---: | :--- | :--- |
| **2026-08-15** | Project inception; Prem begins handwritten notes; identifies uniform counting limitation. | Handwritten Notebook Page 1 |
| **2026-08-16** | Scaffolding build approved by Viveka; initial harvester and tiering architecture drafted. | `docs/session_log.md` |
| **2026-09-10** | Unsupervised Jenks clustering implemented; 1,239 domains categorized. | `scripts/build_tier_map.py` |
| **2026-09-24** | Independent baseline reproduction succeeds bit-for-bit ($28/33$, $+83\text{d}$, $p = 6.62 \times 10^{-5}$). | `scripts/reproduce_baseline.py` |
| **2026-10-01** | Weighted pipeline executed; $13/33$ invariant result observed; Diffuse Ingestion drafted. | `data_derived/ct_results_weighted.csv` |
| **2026-10-05** | Viveka asks $(1,1,1)$ question; test fails ($13/33$ vs $28/33$); single-week bug diagnosed. | `docs/CHAT_SESSION_2026-10-05.md` |
| **2026-10-05** | Formal Methodological Withdrawal Notice issued; code guards (`WITHDRAWN=True`) installed. | `docs/withdrawal_notice_2026-10-05.md` |
| **2026-10-11** | Phase 4 reconciliation; 35-point review triaged (6 moot, 26 addressed); Proposition 1 formalized. | `docs/viveka_phase4_reconciliation_memo_2026-10-11.md` |
| **2026-10-15** | Option C selected; manuscript restructured into diagnostic methods paper. | `docs/viveka_reconciliation_addendum_2026-10-15.md` |
| **2026-10-26** | Complete verification against repo; Ledger L1 resolved (1,239 domains confirmed); pre-submission ready. | `manuscript.tex`, `docs/research_chronology_notes.md` |

---
*End of Master Chronological Research Notes.*
