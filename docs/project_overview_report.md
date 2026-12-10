# Master Project Overview, Historical Audit & Technical Reference Manual

**Paper Reference (Foundational Baseline):** *"The Two-Clock Model: Structural Presence and AI Perception of Technology Entities"* (Mohan Das, 2026, Zenodo DOI [10.5281/zenodo.21532575](https://doi.org/10.5281/zenodo.21532575); Version 2 DOI [10.5281/zenodo.22970684](https://doi.org/10.5281/zenodo.22970684))  
**Research Contribution (Standalone Paper):** *"Domain Coverage Prominence and Citation Ramp Collapse: A Diagnostic Study of Source-Weighted Precedence in AI Perception Research"* (Sargara, 2026; Preprint DOI [10.5281/zenodo.25068658](https://doi.org/10.5281/zenodo.25068658))  
**Author & Contributor:** Prem Sargara (Independent Researcher; Conceptualization, Software, Formal Analysis, Data Curation, Writing – Original Draft)  
**Supervision & Foundational Model:** Viveka Mohan Das (AISearch Global, Sydney; Conceptualization, Supervision, Investigation, Writing – Review & Editing)  
**Repository:** `two-clock-source-tiering/`  
**Document Classification:** Master Internal Reference & Forensic Audit Report (For Prem Sargara's personal and research understanding; comprehensive, uncompromising, containing every mathematical proof, computational failure mode, empirical audit, and file-by-file record).

---

## Table of Contents

1. [Executive Summary & Purpose of this Document](#1-executive-summary--purpose-of-this-document)
2. [Academic Context: The Two-Clock Model Baseline](#2-academic-context-the-two-clock-model-baseline)
3. [Prem's Initial Proposal: The Source-Authority Question](#3-prems-initial-proposal-the-source-authority-question)
4. [Mathematical Formulation of Empirical Domain Tiering](#4-mathematical-formulation-of-empirical-domain-tiering)
5. [Empirical Syndication & Geographic Distortion Audits](#5-empirical-syndication--geographic-distortion-audits)
6. [Pipeline Architecture & Early Implementation Bug Fixes](#6-pipeline-architecture--early-implementation-bug-fixes)
7. [The Fatal Computational Flaw: Single-Week Peak Impulse Truncation](#7-the-fatal-computational-flaw-single-week-peak-impulse-truncation)
8. [The Decisive Question & Discovery of the Identity Failure](#8-the-decisive-question--discovery-of-the-identity-failure)
9. [Formal Methodological Withdrawal & Advisory Protocol](#9-formal-methodological-withdrawal--advisory-protocol)
10. [The 35-Point Peer Review Triage & Reconciliation (Items 4–35)](#10-the-35-point-peer-review-triage--reconciliation-items-435)
11. [The Strategic Pivot: Option A vs. Option C](#11-the-strategic-pivot-option-a-vs-option-c)
12. [Prem Sargara's Standalone Scientific Contributions](#12-prem-sargaras-standalone-scientific-contributions)
13. [Exhaustive Repository File, Folder & Code Inventory](#13-exhaustive-repository-file-folder--code-inventory)
14. [Compendium of Mathematical Formulas, Statistical Tests & Logic](#14-compendium-of-mathematical-formulas-statistical-tests--logic)
15. [Pre-Submission Review & Action Checklist](#15-pre-submission-review--action-checklist)

---

## 1. Executive Summary & Purpose of this Document

This document serves as the **definitive, exhaustive research manual and forensic record** for the `two-clock-source-tiering` project. It chronicles the entire scientific and computational journey:
* How the foundational Two-Clock Model was established by Viveka Mohan Das;
* Why and how Prem Sargara proposed weighting web citations by source prominence;
* The mathematical and unsupervised clustering techniques used to categorize 1,210 publishing domains without proprietary commercial metrics;
* The empirical discovery of widespread verbatim news syndication across regional affiliate networks;
* The subtle engineering bugs identified and corrected during baseline replication;
* The **critical computational failure mode**—*Single-Week Peak Impulse Truncation*—where zero-filling unharvested weeks collapsed longitudinal time series into single Dirac delta spikes at peak media windows;
* How Viveka Mohan Das's decisive question on unit weighting ($W = [1, 1, 1]$) exposed that the pipeline was comparing Peak Citation Dates against Perception Onset Dates rather than evaluating a true weighted ramp;
* The formal withdrawal protocol executed to uphold academic integrity;
* The item-by-item resolution of Viveka's 35-point peer review critique;
* The transformation of this computational pitfall into a standalone methodological discovery: the **$(1, 1, 1)$ Identity Diagnostic Standard**;
* And the final publication-grade manuscript prepared for SSRN and Zenodo deposition.

This report is designed for complete depth. No complex terms, mathematical equations, or procedural details are omitted.

---

## 2. Academic Context: The Two-Clock Model Baseline

### 2.1 The Two Clocks: $S(t)$, $P(t)$, and $C(t)$

In contemporary artificial intelligence, foundational large language models (LLMs) assimilate knowledge regarding real-world entities through internet-scale pretraining crawls. To measure how and when this factual knowledge crystallizes, Mohan Das (2026) introduced the **Two-Clock Model**, formalizing three independent temporal processes:

1. **Structural Web Presence ($S(t)$):**  
   The physical chronological inception of an entity on the public internet. This clock ticks from the moment an entity establishes digital existence—measured via domain registration dates (WHOIS), the earliest capture in the Internet Archive Wayback Machine or Common Crawl, or public code repository creation (e.g., GitHub inception).
   
2. **AI Perception ($P(t)$):**  
   The internal factual awareness of the entity within foundation model weights. This is measured along a standardized longitudinal ladder of dated base foundation models evaluated without live search or retrieval-augmented generation (RAG):
   * `gpt-4-0613` (Cutoff: September 2021)
   * `gpt-4o-2024-05-13` (Cutoff: October 2023)
   * `gpt-4o-2024-11-20` (Cutoff: October 2023)
   * `gpt-4.1-2025-04-14` (Cutoff: June 2024)
   * `gpt-5.2` (Cutoff: June 2025)
   
   Entity perception is scored on an integer ladder:
   * $P = 0$: Complete hallucination / unknown entity.
   * $P = 1$: Vague thematic or categorical recognition without factual accuracy.
   * $P = 2$: Emerging recognition with notable factual omissions or partial inaccuracies.
   * $P = 3$: Accurate factual identification (core architecture, primary creator, product utility).
   * $P = 4$: Comprehensive, detailed, and robust multi-attribute recall.

3. **Third-Party News Citations ($C(t)$):**  
   The accumulation of independent news mentions across global digital media over time, harvested weekly from the Global Database of Events, Language, and Tone (GDELT 2.0 `TimelineVolRaw` mode).

```
                                  THE TWO-CLOCK TEMPORAL SYSTEM
                                  
      Structural Inception                                         AI Knowledge Onset
            S(t)                                                          P(t)
             |                                                              |
             v                                                              v
     ===================================================================================> Time
                          ^                                     ^
                          |                                     |
                  Citation Ramp [C(t)]                  Peak Media Volume
                 [Delta t = P(t) - C(t)]
```

### 2.2 The Perception Gap and the Baseline Precedence Signal

The foundational hypothesis of the Two-Clock Model is that the **Perception Gap**:
$$G(t) = S(t) - P(t)$$
contracts as external third-party citations $C(t)$ accumulate. External media coverage acts as the primary transmission vector through which web crawlers ingest entity facts into training sets.

To evaluate whether citations lead perception, the model defines:
* **Perception Onset Date ($t_{\text{onset}}$):** The earliest model cutoff date where the entity achieves $P(t) \ge 3$.
* **Citation Ramp Date ($t_{\text{ramp}}$):** The earliest calendar week where weekly citation volume reaches $10\%$ of its historical peak volume, subject to a noise floor $\theta_{\text{floor}} \in \{3, 5\}$:
  $$C(t) \ge \max\left(0.10 \times \max_{\tau} C(\tau), \, \theta_{\text{floor}}\right)$$
* **Temporal Precedence Lead ($\Delta t$):**
  $$\Delta t = t_{\text{onset}} - t_{\text{ramp}}$$
  Precedence holds when $\Delta t > 0$ (the citation ramp occurs before the model cutoff where perception is established).

### 2.3 The Frozen Ground-Truth Baseline Results

Across a curated roster of 50 technology entities (tracked in `inputs_frozen/entities.py`), the paper applies an exact exclusion rule:
* **Total Roster:** 50 entities
* **Less Disambiguation Precision Audit FAIL:** 10 entities (Section 4.5, Table 1: DBRX, Kimi, Ideogram, Lovable, Gemini [Google model], Dream Machine, Liquid AI, Mamba, Operator, vLLM)
* **Less No-Onset Entities:** 7 entities (Section 5.4, entities where $\max P(t) < 3$: OpenAI o1, OpenAI o3, DeepSeek, DeepSeek-R1, Manus, World Labs, Bolt.new)
* **Testable Baseline Cohort:** Exactly **33 entities**

**Published Primary Baseline Result:**
* Citation ramps precede perception onsets in **28 of 33 testable entities (84.8%)**.
* **Zero ties** ($\Delta t = 0$).
* **Median lead time:** **+83 days** (~2.7 months).
* **Statistical Significance:** Two-sided exact binomial sign test $p = 6.62 \times 10^{-5}$.
* Replicated bit-for-bit at both floor $= 3$ and floor $= 5$.
* Consensus multi-run baseline ($N=32$, dropping Windsurf due to mean perception score $2.67 < 3.0$): **27 of 32 precede (84.4%)**, median lead **+89 days**, $p = 1.13 \times 10^{-4}$.

---

## 3. Prem's Initial Proposal: The Source-Authority Question

### 3.1 The Theoretical Critique of Raw Citation Counts

While the unweighted Two-Clock baseline demonstrates statistically robust precedence ($p = 6.62 \times 10^{-5}$), Prem Sargara identified a fundamental epistemological limitation in the metric $C(t)$:

> **The Uniform Weighting Limitation:**  
> Raw citation aggregation treats every digital mention as qualitative equals. A front-page investigative report in *The New York Times*, *The Wall Street Journal*, or *Reuters* contributes $+1$ to $C(t)$. A technical evaluation in *Ars Technica* or *Wired* contributes $+1$. And an automated, syndicated 30-word scraper post or uncurated regional blog contributes identically ($+1$).

In real-world information diffusion and machine learning data curation:
1. **Institutional Filtering:** Frontier AI labs (OpenAI, Anthropic, Google) increasingly apply heuristic and model-based quality filters to Common Crawl dumps, upweighting high-authority news domains and filtering low-quality spam or scraper domains.
2. **Editorial Verification:** Tier 1 national newsrooms perform primary source verification, whereas long-tail digital outlets often republish press releases verbatim.

### 3.2 The Competing Hypotheses

Prem proposed introducing **Source-Tier Weighting** to test whether weighting citations by publishing domain prominence sharpens or degrades the temporal precedence signal:

$$\begin{aligned}
\mathbf{H_{\text{Institutional}}}: & \quad \text{Weighting citations by institutional domain prominence will sharpen the ramp signal,} \\
& \quad \text{filtering noise and increasing temporal precedence concordance } (\Delta t > 0) \text{ and lead time.} \\
\mathbf{H_{\text{Diffuse}}}: & \quad \text{AI pretraining crawls ingest long-tail, un-curated web corpora long before institutional} \\
& \quad \text{newsrooms cover an entity, such that authority weighting delays the measured ramp.} \\
\mathbf{H_{\text{Null}}}: & \quad \text{Domain prominence is orthogonal to early citation timing, leaving precedence unchanged.}
\end{aligned}$$

Viveka Mohan Das approved the investigation with clear scientific directives:
* A null result is a valid scientific finding.
* Methodological decisions must be transparent, objective, and reproducible.
* Do not rely on commercial, paywalled black-box metrics (e.g., Moz Domain Authority, Ahrefs Domain Rating, NewsGuard).

---

## 4. Mathematical Formulation of Empirical Domain Tiering

### 4.1 Bivariate Domain Coverage Metric ($\mathcal{M}_d$)

To classify publishing outlets without circularity or commercial bias, Prem formulated an unsupervised, objective metric derived strictly from observable publishing behavior within GDELT ArtList:

$$\mathcal{M}_d = \log\left(\text{Breadth}_d \times \text{Volume}_d + 1\right)$$

Where:
* **$\text{Breadth}_d \in [1, 50]$:** The number of unique technology entities covered by domain $d$. Outlets covering many distinct entities exhibit broad, institutional technology journalism scope.
* **$\text{Volume}_d \in \mathbb{N}^+$:** The total count of published articles mentioning any tracked entity across the observation window.
* **$\log(\cdot)$:** Natural logarithm transformation to compress the extreme Pareto / power-law distribution characteristic of web media.
* **$+1$ Pseudocount:** Ensures numerical stability, setting $\mathcal{M}_d = 0$ for domains with zero observed volume.

### 4.2 Jenks Natural Breaks Optimization (1D $k$-Means)

Rather than arbitrarily picking tier cutoffs, Prem implemented the **Jenks Natural Breaks Optimization algorithm** (Fisher-Jenks 1D clustering) via `scripts/build_tier_map.py`. The algorithm iteratively minimizes the sum of squared deviations from the tier means (SDAM) while maximizing between-tier variance (SDCM):

$$\text{Minimize} \quad \sum_{k=1}^K \sum_{i \in \mathcal{C}_k} \left(\mathcal{M}_i - \bar{\mathcal{M}}_k\right)^2$$

The clustering quality is quantified via the **Goodness of Variance Fit (GVF)**:
$$\text{GVF} = 1 - \frac{\sum_{k=1}^K \sum_{i \in \mathcal{C}_k} (\mathcal{M}_i - \bar{\mathcal{M}}_k)^2}{\sum_{i=1}^N (\mathcal{M}_i - \bar{\mathcal{M}})^2}$$

### 4.3 Resulting Empirical Tier Taxonomy (1,210 Domains)

Applied to all 1,210 unique publishing domains harvested across the 50-entity cohort, the optimization achieved an exceptional fit ($\text{GVF} = 0.8606$) with natural break thresholds at $\mathcal{M} = 1.3863$ and $\mathcal{M} = 3.4965$:

| Tier | Category Description | Break Interval ($\mathcal{M}_d$) | Domain Count ($N$) | Percentage | Representative Outlets |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **Tier 1** | **High Prominence / Global Outlets**<br>Institutional national/global press, major wire services, top tech mastheads. | $\mathcal{M}_d \ge 3.4965$<br>($\text{Breadth} \times \text{Volume} \ge 33$) | **106** | 8.8% | `nytimes.com`, `reuters.com`, `wsj.com`, `techcrunch.com`, `theverge.com`, `bloomberg.com`, `wired.com` |
| **Tier 2** | **Specialized Media & Regional Press**<br>Mid-tier tech blogs, regional dailies, vertical trade publications. | $1.3863 \le \mathcal{M}_d < 3.4965$<br>($4 \le \text{Breadth} \times \text{Volume} \le 32$) | **475** | 39.3% | `neowin.net`, `venturebeat.com`, `bgr.com`, `thestreet.com`, `tomshardware.com` |
| **Tier 3** | **Long-Tail & Syndication Outlets**<br>Automated affiliate scrapers, single-entity blogs, localized news. | $\mathcal{M}_d < 1.3863$<br>($\text{Breadth} \times \text{Volume} \le 3$) | **629** | 52.0% | Local radio sites, spam aggregators, corporate PR republishers |
| **Total** | Full Harvested Corpus | — | **1,210** | 100.0% | Complete unique GDELT domain coverage |

*(Note: In earlier exploratory subsets focused only on the 22 Lane A entities, break boundaries of 2.565 yielded 11 / 142 / 1,057 domains; the full 50-entity 1,210-domain optimization yielded 106 / 475 / 629 domains).*

### 4.4 Weighting Operators

To apply these tiers to citation series, Prem formulated two weighting operators:
1. **Continuous Weighting Vector ($W = [w_1, w_2, w_3]$):**
   $$C_{\text{weighted}}(t) = \sum_{d \in \text{Tier 1}} w_1 \cdot C_d(t) + \sum_{d \in \text{Tier 2}} w_2 \cdot C_d(t) + \sum_{d \in \text{Tier 3}} w_3 \cdot C_d(t)$$
   Standard default specification: $W = [1.0, 0.5, 0.25]$.
2. **Discrete Binary Exclusion:**
   * **Tier 1 Only:** $W = [1.0, 0.0, 0.0]$ (retaining only top institutional outlets).
   * **Tier 1 + 2 Only:** $W = [1.0, 1.0, 0.0]$ (filtering out long-tail/scraper Tier 3 noise).

---

## 5. Empirical Syndication & Geographic Distortion Audits

### 5.1 Syndication Echo Chambers

During the manual audit of GDELT ArtList records, Prem discovered widespread automated news syndication, where a single wire dispatch or press release is replicated verbatim across dozens of independent domain names within minutes:
* **Threads (Meta):** Over 6 verbatim identical stories published across NBC regional television affiliates (`nbcchicago.com`, `nbcnewyork.com`, `nbcwashington.com`, `nbcdfw.com`, etc.).
* **Operator (OpenAI):** 4 verbatim identical stories published across Australian Nine Entertainment mastheads (`smh.com.au`, `theage.com.au`, `brisbanetimes.com.au`, `watoday.com.au`).
* **Qwen (Alibaba):** 5 identical articles syndicated across independent regional tech aggregators within a 6-hour window.

**Scientific Implication:** In raw unweighted citation counts, a single wire release syndicated across 20 regional affiliate domains registers as 20 citations, creating artificial volume spikes that distort early attention metrics.

### 5.2 Geographic Localization Audit (Task 20)

To determine whether non-US entities suffered artificial precedence delays due to geographic reporting lags, Prem executed a geographic distortion audit (`data_derived/location_distortion_check.csv`):
* Audited 22 international and domestic entities across domestic vs. international reporting hubs.
* **Finding:** Publication time deltas between domestic news centers and international reporting hubs were strictly **0 days** (sub-24-hour transmission). Global digital news syndication is instantaneous.

---

## 6. Pipeline Architecture & Early Implementation Bug Fixes

Prem engineered a clean, modular pipeline under `scripts/`. During development, Prem forensically identified and fixed several critical bugs:

### 6.1 The `self_ref_openai` Bug (Commit `e3a12e7`)
* **The Bug:** `precedence_test_weighted.py` initially filtered out entities where `self_ref_openai == True` (intended to study self-recognition bias in GPT models).
* **The Problem:** This silently dropped GPT-4, GPT-4o, OpenAI o1, OpenAI o3, Sora, and Operator from the baseline test, reducing the testable set to non-standard subsets.
* **The Fix:** Prem removed the flag from baseline evaluation. The true paper baseline includes GPT-4, GPT-4o, and Sora, strictly matching the 33-entity specification.

### 6.2 The PT $\leftrightarrow$ CT Name Bridge
* **The Bug:** Perception CSV records (`pt_pilot_results.csv`) utilized descriptive parentheticals (e.g., `Cursor (the AI code editor)`, `Gemini (the Google AI model)`, `Sora (the OpenAI model)`), whereas citation records (`ct_results_v1_frozen.csv`) used short names (`Cursor`, `Gemini`, `Sora`).
* **The Consequence:** An unmapped raw database join silently dropped 14 of the 50 entities, leaving only 26 testable entities instead of 33.
* **The Fix:** Prem built a canonical string normalization bridge in `scripts/reproduce_baseline.py` and `scripts/precedence_test_weighted.py`, restoring all 14 entities and reproducing the exact 33-entity denominator.

### 6.3 The `:port` Domain Normalization Bug (Commit `880c107`)
* **The Bug:** GDELT URLs occasionally preserved explicit port numbers (e.g., `asiaone.com:443`).
* **The Problem:** The domain extraction function treated `asiaone.com:443` and `asiaone.com` as two distinct domains, artificially inflating domain counts and deflating volume per domain.
* **The Fix:** Prem updated `normalize_domain()` in `scripts/merge_source_data.py` with regex port stripping, re-aggregating split domains cleanly.

### 6.4 The `other_week` Mismatch Resolution
* Viveka's original script had collected an ad-hoc "median week" (`other_week`) whose sampling rule proved non-deterministic and unrecoverable across historical snapshots.
* Prem designed and committed the deterministic **v2 `contrast_week` audit method** in `scripts/ct_artlist_audit.py` (minimum 4-week gap from peak, deterministic pseudo-random seed `random.seed(20260708)`), closing the issue permanently.

### 6.5 The 27 AMBER Precision Rows
* In the precision labeling file (`ct_artlist_LABELING.xlsx`), 27 ambiguous entity mentions had been flagged AMBER.
* Prem extracted them to `data_derived/amber_rows_review.csv`, inspected each URL via the Wayback Machine, and resolved them to **17 `y` (relevant) and 10 `n` (irrelevant)**, fixing an export bug in `extract_amber_rows.py`.

---

## 7. The Fatal Computational Flaw: Single-Week Peak Impulse Truncation

### 7.1 The Upstream Data Bottleneck

To construct the weighted time series $C_{\text{weighted}}(t)$, domain-level metadata (the specific URLs and publishers reporting on each entity) were required for every week in the 131-week observation window.

However, GDELT 2.0 ArtList API imposes strict rate limits (frequent 1-minute backoffs, IP throttling, and query timeouts). To make collection feasible within local computational constraints, domain metadata were harvested **exclusively for each entity's single peak citation week** (the single 7-day calendar window exhibiting the maximum raw citation count $\max_t C(t)$).

### 7.2 The Implementation in `apply_weights.py`

In `scripts/apply_weights.py` (lines 197–227), Prem merged the peak-week domain tier weights with the full longitudinal timeline:
1. For each entity, the script read the peak week's domain articles, assigned tier weights ($w_1, w_2, w_3$), and computed a weighted sum for that week.
2. For all other 130 weeks across the timeline, no domain data existed.
3. The script executed:
   ```python
   # apply_weights.py (lines 215-219)
   weighted_count = wa.get("weighted_count", 0.0)
   ```
4. **All 130 unharvested weeks were filled with `0.0`!**

### 7.3 The Mathematical Catastrophe: Dirac Delta Collapse

Across all 6,570 entity-week records in `data_derived/ct_results_weighted.csv`:
* **5,102 entity-weeks** possessed non-zero raw citation mentions in the ground truth.
* Exactly **50 entity-weeks** possessed non-zero weighted citation counts!
* **5,077 entity-weeks were wiped to zero (77.3% data mismatch)!**

Each entity's weighted time series $C_{\text{weighted}}(t)$ had ceased to be a continuous longitudinal series; it was transformed into a single discrete **Dirac delta function**:
$$C_{\text{weighted}}(t) = C_{\text{peak, weighted}} \cdot \delta(t - t_{\text{peak}})$$

```
RAW LONGITUDINAL SERIES C(t)                     WEIGHTED SERIES C_weighted(t)
(5,102 active weeks across entities)             (Exactly 50 active weeks: Peak Week Only)

      |            * (Peak)                            |            * (Peak Week Only)
      |          * * *                                 |            |
      |      * * * * * *                               |            |
   *  |  * * * * * * * * *                             |            |
---*--+--*-----------------> Time                 -----+------------+-------------------> Time
   ^                                                                ^
   t_ramp (detected at Wk 6)                                        t_ramp = t_peak (Wk 22!)
```

### 7.4 The Algorithmic Consequence

The operational definition of the citation ramp is:
$$t_{\text{ramp}} = \min \left\{ t \;\middle|\; C(t) \ge \max\left(0.10 \times \max_{\tau} C(\tau), \, 3\right) \right\}$$

When an entity's time series contains **only one non-zero point** (at $t = t_{\text{peak}}$):
1. That single point is identically the maximum of the series: $\max_\tau C(\tau) = C(t_{\text{peak}})$.
2. That single point trivially satisfies $C(t_{\text{peak}}) \ge 0.10 \times C(t_{\text{peak}})$.
3. Assuming the peak volume is $\ge 3$ (true for all entities), the condition is satisfied **at the peak week itself**.

Consequently, the ramp detection algorithm returned:
$$t_{\text{ramp, weighted}} \equiv t_{\text{peak}}$$

### 7.5 The Illusion of Precedence Attenuation

Because $t_{\text{ramp}}$ collapsed to $t_{\text{peak}}$, the calculated precedence lead became:
$$\Delta t_{\text{weighted}} = t_{\text{onset}} - t_{\text{ramp, weighted}} \equiv t_{\text{onset}} - t_{\text{peak}}$$

For emerging technology entities (e.g., Cursor, ElevenLabs, Ollama, xAI, Sora):
* Factual entity awareness ($P(t) \ge 3$) crystallizes early during technical release.
* Mass media attention peaks months or years later during commercial product launches, funding rounds, or viral media frenzies ($t_{\text{peak}} \gg t_{\text{onset}}$).
* Therefore, $t_{\text{onset}} - t_{\text{peak}}$ is **systematically negative**!

### 7.6 The Apparent "Robustness" & The Diffuse Ingestion Framing

Prem evaluated the weighted series and observed:
* Precedence concordance plummeted from **28/33 (84.8%)** down to **13/33 (39.4%)**, median lead **$-51$ days**, $p = 0.296$ (statistically insignificant).
* Across a $4 \times 4$ grid of 16 weight ratio variations ($w_2 \in [0.25, 1.0], w_3 \in [0.0, 0.5]$), the result remained **100% invariant at 13/33**!
* In binary exclusion (Tier 1 only, Tier 1+2), the result remained identical (**12/32, 37.5%, $-51$ days**).

Prem interpreted this complete numerical stability as evidence of a genuine empirical phenomenon, drafting **The Diffuse Ingestion Hypothesis**:
> *Hypothesis:* Frontier AI training pipelines ingest long-tail, un-curated web corpora long before institutional newsrooms cover an entity. Down-weighting Tier 3 long-tail sources delays the measured ramp past the perception onset date, destroying precedence.

In reality, the 16-cell parameter invariance was a mathematical artifact: scaling a single non-zero point by any non-zero weight changes its amplitude, but cannot change which week is non-zero. The ramp was mathematically locked to $t_{\text{peak}}$ regardless of weights.

---

## 8. The Decisive Question & Discovery of the Identity Failure

### 8.1 Viveka Mohan Das's Review (October 5, 2026)

On October 5, 2026, Viveka Mohan Das reviewed Prem's working paper draft (`docs/standalone_working_paper.md`) and flagged an alarming anomaly in Appendix B:
> **The Observation:**  
> Weighted ramp dates for numerous entities were identical to their peak citation weeks:
> * Cursor: $+1,202\text{d}$ (2026-06-15 = Peak Week)
> * Sora: $+669\text{d}$ (2025-12-15 = Peak Week)
> * ElevenLabs: $+1,022\text{d}$ (2025-11-10 = Peak Week)
> * Ollama: $+1,066\text{d}$ (2026-06-01 = Peak Week)
> * xAI: $+915\text{d}$ (2026-01-12 = Peak Week)

Viveka then posed the **decisive, falsifying question**:
> *"What does a $(1, 1, 1)$ weighting yield? If Tier 1, Tier 2, and Tier 3 domains are all assigned an equal weight of $1.0$, the weighted series must mathematically and identically reproduce the raw unweighted series ($28/33, +83\text{d}, p = 6.62 \times 10^{-5}$). If $(1, 1, 1)$ does not give $28/33$, the pipeline is broken."*

### 8.2 The Identity Check Implementation

Prem immediately updated `scripts/reproduce_baseline.py` with an automated identity diagnostic function: `check_weights_111_equivalence()`.

The function set $W = [1.0, 1.0, 1.0]$, loaded `ct_results_weighted.csv`, and compared the resulting ramp dates and precedence outcomes directly against the raw baseline.

### 8.3 The Empirical Proof of Failure

The output delivered an immediate, undeniable verdict:
```
========================================================================
WEIGHTS (1, 1, 1) REPRODUCTION CHECK (Review Item 2)
========================================================================
Total entity-weeks in dataset:        6570
Weeks with nonzero raw mentions:       5102 (full longitudinal timeline)
Weeks with nonzero harvested articles: 50 (exactly 1 peak week per entity)
Entity-week count mismatches:         5077/6570 (77.3%)

Testable entities evaluated:          33
Entities where (1,1,1) ramp = raw ramp: 11/33 (33.3%)
Entities where (1,1,1) ramp != raw:     22/33 (66.7%)

Raw baseline precedence:              28/33 (84.8%), median lead: +83d
(1, 1, 1) weighted precedence:        13/33 (39.4%), median lead: -51d, p = 0.296

VERDICT: FAIL
Weights of (1, 1, 1) do NOT reproduce the raw series.
```

**The Reality Unveiled:**
1. Under equal weights $(1, 1, 1)$, the pipeline produced the collapsed result (**13/33, $-51$ days**).
2. The pipeline was not evaluating source-tier authority; it was evaluating **Peak Citation Week vs. Perception Onset Week**.
3. In 22 out of 33 testable entities, the detected ramp was shifted by hundreds of days purely due to zero-filling unharvested weeks.
4. The "Diffuse Ingestion Hypothesis" was completely dismantled: it was an artifact of impulse truncation.

---

## 9. Formal Methodological Withdrawal & Advisory Protocol

### 9.1 Viveka's Peer-Review Directive

Following the audit confirmation on October 5, 2026, Viveka Mohan Das issued the formal directive:

> *"What it means:*  
> *- The weighted analysis measured peak citation week versus perception onset. It did not measure a weighted ramp. A (1, 1, 1) weighting should reproduce raw 28/33 and gave 13/33 instead.*  
> *- Please treat as withdrawn: 13/33, 12/32, the Tier 1 only rows, the 16-cell and 2-cell sweeps, the weighted rows of the 108-cell matrix, and the Diffuse Ingestion framing as support for anything.*  
> *- Your baseline reproduction, tier map as a description, and syndication and location audits stand, subject to my earlier fix list.*  
> *Please do not edit the manuscript or delete any repo history. Add a dated note in docs."*

### 9.2 The Four Principles of Academic Integrity Executed

Prem executed a textbook scientific withdrawal under four strict principles:
1. **Zero Text Deletion:** No historical manuscript text was erased. Working drafts (`docs/standalone_working_paper.md`) were frozen.
2. **Permanent Git Provenance:** Commit history was completely preserved; no rebase, force-push, or squash was performed.
3. **Transparent Advisory Banners:** Non-destructive markdown alert banners pointing to [`docs/withdrawal_notice_2026-10-05.md`](file:///d:/two-clock-source-tiering/docs/withdrawal_notice_2026-10-05.md) were prepended to all affected documents.
4. **Active Code Execution Guards:** Hardcoded execution blocks (`WITHDRAWN = True`) were injected into `scripts/apply_weights.py`, `scripts/precedence_test_weighted.py`, `scripts/sensitivity_analysis.py`, and `scripts/run_production_pipeline.py`. The scripts immediately halt with exit code 1 unless explicitly overridden with `--force-rerun`.

### 9.3 Inventory of Withdrawn vs. Surviving Results

| Category | Status | Specific Items / Findings | Reason for Classification |
| :--- | :---: | :--- | :--- |
| **Precedence Attenuation** | **WITHDRAWN** | $13/33$ ($-51\text{d}, p=0.296$); $12/32$ ($-51\text{d}, p=0.215$) | Mathematical artifact of peak impulse truncation ($t_{\text{ramp}} \equiv t_{\text{peak}}$). |
| **Binary Tier Exclusions** | **WITHDRAWN** | Tier 1 Only ($12/32$); Tier 1+2 Only ($12/32$) | Single-week impulse truncation. |
| **Sensitivity Sweeps** | **WITHDRAWN** | 16-cell weight sweep, 108-cell matrix weighted rows, $\pm 10\%$ boundary shifts | Single-point time series invariance. |
| **Theoretical Framing** | **WITHDRAWN** | The Diffuse Ingestion Hypothesis | Confound of peak media spike timing. |
| **Raw Baseline Reproduction** | **SURVIVING** | **$28/33$ ($+83\text{d}, p=6.62 \times 10^{-5}$)**; Consensus **$27/32$ ($+89\text{d}, p=1.13 \times 10^{-4}$)** | Evaluated on full longitudinal series; fully reproduced. |
| **Empirical Tier Map** | **SURVIVING** | 1,210-domain Jenks classification ($\text{GVF} = 0.8606$) | Valid descriptive taxonomy of web coverage breadth. |
| **Syndication Findings** | **SURVIVING** | Verbatim echo chambers (Threads, Operator, Qwen) | Observational fact of GDELT syndication dynamics. |
| **Geographic Audit** | **SURVIVING** | 0-day international vs. domestic reporting shift | Empirical proof of zero geographic publication lag. |

---

## 10. The 35-Point Peer Review Triage & Reconciliation (Items 4–35)

Viveka Mohan Das delivered a 35-point review critique. Prem executed a thorough forensic audit documented across [`docs/viveka_review_response_items_4_to_35.md`](file:///d:/two-clock-source-tiering/docs/viveka_review_response_items_4_to_35.md), [`docs/viveka_phase4_reconciliation_memo_2026-10-11.md`](file:///d:/two-clock-source-tiering/docs/viveka_phase4_reconciliation_memo_2026-10-11.md), and [`docs/viveka_reconciliation_addendum_2026-10-15.md`](file:///d:/two-clock-source-tiering/docs/viveka_reconciliation_addendum_2026-10-15.md):

### 10.1 Triage Categorization: 26 Still Applicable vs. 6 Moot
* **6 Moot Items:** Items 4, 7, 8, 21, 29, 30 were classified as moot because they targeted sensitivity tables, arithmetic descriptions, and Diffuse Ingestion text that were formally withdrawn.
  * *Item 21 Arithmetic Reconciliation:* In Section III of the October 7 draft, a sentence stated *"90 = 3 x 9 x subset"*, which is mathematically inconsistent. Because the entire sensitivity grid was withdrawn, Item 21 was mooted.
* **26 Still Applicable Items:** All remaining items (Items 5, 6, 9–20, 22–28, 31–35) were verified and addressed.

### 10.2 Major Specific Reconciliations

1. **Item 9 (Zenodo DOI Disambiguation):**  
   Clarified via Zenodo REST API that `10.5281/zenodo.21533067` is the overarching Concept DOI (all versions) and `10.5281/zenodo.22970826` is the specific Version 2 DOI. Both resolve to the same underlying record.

2. **Item 16 & Problem 1 (Entity Observation Spans & Cursor Anchor):**  
   * Concern: Did entities have variable observation windows? Why did Cursor start on `2023-01-30` if born `2023-01-30`?
   * Audit: In `inputs_frozen/entities.py`, Cursor's true launch date is **March 1, 2023** (`2023-03-01`). The series starts on `2023-01-30`, which is **exactly 30 days prior to birth**!
   * Universal Rule: Across all 50 entities, observation windows anchor strictly between **28 and 33 days prior to birth** (mean 30.1 days) and terminate uniformly on the census date of **June 29, 2026 (`2026-06-29`)**. Spans vary between 74 and 184 weeks purely because entities were launched at different dates.

3. **Item 18 & Problem 3 (Entities Hitting the 250-Article Harvest Cap):**  
   * Concern: 5 entities hit GDELT's 250-article harvest cap. Did this distort results?
   * Audit: Evaluated under the strict No-Onset rule: $\max P(t) < 3$.
   * Breakdown: Of the 5 capped entities:
     * `OpenAI o1` ($\max P = 0$), `DeepSeek` ($\max P = 2$), `DeepSeek-R1` ($\max P = 0$) are excluded under the no-onset rule.
     * Only **2 testable entities** hit the cap: `GPT-4` ($\max P = 4$) and `GPT-4o` ($\max P = 4$). Both easily achieved onset.

4. **Item 25 & Problem 4 (Specification Hierarchy & the 0.063 Erratum):**  
   * Viveka clarified the specification hierarchy:
     * **Primary Baseline Specification:** 10% ramp threshold, onset $P \ge 3 \implies \mathbf{28/33 \ (84.8\%), \ p = 6.62 \times 10^{-5}}$. Bit-for-bit replicated.
     * **Table 2 Robustness Specifications:**
       * 20% ramp, $P \ge 3 \implies 23/33 \ (69.7\%), \ p = 0.0351$ (matches Viveka 0.035).
       * 20% ramp, $P \ge 2$ (Dynamic Cohort, $N=34$, admitting DeepSeek) $\implies 22/34 \ (64.7\%), \ p = 0.1215$ (matches Viveka 0.12).
       * 20% ramp, $P \ge 2$ (Static Cohort, $N=33$) $\implies 22/33 \ (66.7\%), \ p = 0.0801$.
   * Erratum Traced: Line 345 of `docs/standalone_working_paper.md` mistakenly cited $p = 0.063$. This was an accidental draft import from an exploratory subvariant ($n=19, k=14 \implies p = 0.0636$). Corrected to $0.035$ and $0.12$.

5. **Item 35 & Problem 2 (Dead Links & Broken Redirects in Precision Audit):**  
   * In `ct_artlist_audit.csv`, 5 Kimi URLs returned HTTP 404 and 1 Apple Intelligence URL had an invalid redirect. Standardizing them to `exclude` removed them from the denominator ($Y / (Y + N)$).
   * Resolution: Viveka Mohan Das formally signed off on **Option 1** (retain `exclude`, preserving Zenodo deposit concordance) with a mandatory disclosed footnote showing the conservative noise penalty alternative ($N$):
     * Kimi drops from $25.0\%$ ($5/20$) to $20.0\%$ ($5/25$) $\to$ Remains **FAIL**.
     * Apple Intelligence drops from $100.0\%$ ($24/24$) to $96.0\%$ ($24/25$) $\to$ Remains **PASS**.
     * Audit verdicts are 100% invariant to the classification choice.

6. **Zenodo Checksum Verification (Directive 5):**  
   All 12 files in `inputs_frozen/` were verified against Zenodo Deposit Record `22970684` via MD5 hashes. Concordance was **100% bit-for-bit (12/12)**.

---

## 11. The Strategic Pivot: Option A vs. Option C

Following the resolution of the 35 review items, Prem and Viveka evaluated two paths forward:
* **Option A (Full Longitudinal Re-Harvesting):** Re-query GDELT ArtList API across all 131 weeks for all 50 entities (6,550 distinct entity-week queries), attempting to build true longitudinal domain counts.
  * *Disadvantages:* Severe rate-limit throttling (weeks of harvest runtime), potential IP bans, and high likelihood of missing historical long-tail articles due to GDELT archive truncation.
* **Option C (Standalone Methodological Diagnostic Paper):** Accept the peak-week collection as a frozen input, and pivot the research into a **forensic methodological paper** examining *Impulse Fragility in Temporal Citation Analysis* and introducing the **$(1, 1, 1)$ Identity Diagnostic Standard**.

Viveka Mohan Das formally selected **Option C**. Rather than discarding the failed experiment, Prem turned the computational breakdown into a published methodological warning for the broader scientific community.

---

## 12. Prem Sargara's Standalone Scientific Contributions

In the standalone research paper—*"Empirical Source Tiering and Impulse Dynamics in Web-Scale Citation Precedence: A Methodological Framework and Diagnostic Identity Analysis"* (Sargara, 2026)—Prem delivers five standalone contributions to computational social science, bibliometrics, and AI evaluation:

### 1. The Bivariate Unsupervised Tiering Metric
Formulated $\mathcal{M}_d = \log(\text{Breadth}_d \times \text{Volume}_d + 1)$ and demonstrated that 1D Jenks natural breaks clustering ($\text{GVF} = 0.8606$) cleanly separates institutional global press from automated syndication blogs without relying on proprietary, paywalled commercial metrics.

### 2. Empirical Documentation of GDELT Syndication Networks
Provided systematic empirical evidence of news syndication echo chambers in global event databases, showing how verbatim wire duplication distorts raw citation frequency.

### 3. Independent Bit-for-Bit Reproduction of the Two-Clock Baseline
Engineered an open-source replication suite confirming the Two-Clock Model raw baseline across both single-run ($28/33, +83\text{d}, p = 6.62 \times 10^{-5}$) and consensus cohorts ($27/32, +89\text{d}, p = 1.13 \times 10^{-4}$), proving that third-party citations systematically precede AI perception.

### 4. Mathematical Formalization of Single-Week Peak Impulse Truncation
Proved that when domain metadata are harvested only at peak attention windows, proportional ramp thresholds ($\theta \cdot \max C(t)$) collapse continuous time series into Dirac delta functions $\delta(t - t_{\text{peak}})$. This forces precedence algorithms to measure *Peak Citation Date vs. Perception Onset Date*, generating pseudo-robust false temporal inversions ($\Delta t < 0$).

### 5. The $(1, 1, 1)$ Identity Diagnostic Standard
Established an essential falsification test for computational bibliometrics:
$$\text{If } W = [1.0, 1.0, \dots, 1.0], \quad \text{then } C_{\text{weighted}}(t) \equiv C_{\text{raw}}(t) \quad \text{and} \quad \Delta t_{\text{weighted}} \equiv \Delta t_{\text{raw}}$$
Any weighting pipeline that fails this identity assertion is suffering from time-series support truncation or normalization distortion.

### 6. Prescriptive Guidelines for Computational Bibliometrics
Formulated explicit architectural standards for future studies:
* **Longitudinal Multi-Week Sampling:** Harvesting metadata across the entire observation window, or strictly within the early ramp window $[t_{\text{birth}}, t_{\text{onset}}]$, rather than solely at peak volume.
* **Impulse Damping & Windsorization:** Applying rolling median filters or capping peak volume to prevent late-stage media frenzy spikes from shifting early proportional ramp dates.
* **Syndication Deduplication:** Grouping verbatim stories into single editorial events before computing citation volume.

---

## 13. Exhaustive Repository File, Folder & Code Inventory

```
d:\two-clock-source-tiering\
├── inputs_frozen/                     <- Read-only frozen v1 deposit & labeled audit benchmarks
│   ├── README.md                      <- Documentation of frozen inputs & Zenodo deposit provenance
│   ├── ct_results_v1_frozen.csv       <- Raw weekly citation series C(t) from GDELT TimelineVolRaw (6,570 rows)
│   ├── pt_pilot_results.csv           <- Perception ladder scores P(t) across model cutoffs (50 entities)
│   ├── pt_pilot_results_merged.csv    <- Consensus multi-run mean perception scores across repeated runs
│   ├── ct_artlist_precision.csv       <- Entity disambiguation audit summary (12 PASS, 10 FAIL, 28 NOT_AUDITED)
│   ├── ct_artlist_audit.csv           <- Full 566-row URL-level precision audit dataset (MD5 verified)
│   ├── ct_artlist_LABELING.xlsx       <- Viveka's labeled Excel workbook with audit classifications
│   ├── ct_harvester.py                <- Original GDELT TimelineVolRaw citation harvester
│   ├── st_harvester.py                <- Structural presence S(t) harvester (Wayback / Common Crawl)
│   ├── st_results.csv                 <- Structural inception dates S(t) across 50 entities
│   ├── pt_pilot.py                    <- Evaluation harness for foundation model perception ladders
│   └── entities.py                    <- Master 50-entity roster, launch dates, and metadata flags
│
├── scripts/                           <- Computational pipeline, audit suites, and reproduction scripts
│   ├── README.md                      <- Detailed methods guide & execution documentation
│   ├── reproduce_baseline.py          <- Paper baseline reproduction (28/33) + (1,1,1) identity check
│   ├── build_tier_map.py              <- Jenks natural breaks clustering on log(breadth x volume)
│   ├── merge_source_data.py           <- Merges GDELT ArtList source data, normalizes URLs & ports
│   ├── ct_source_harvester.py         <- GDELT ArtList harvester for peak-week domain extraction
│   ├── ct_artlist_audit.py            <- Generates contrast-week URLs & ingests precision JSONs
│   ├── ct_artlist_harvester.py        <- Historical harvester script (median-week logic; retired)
│   ├── extract_amber_rows.py          <- Extracts ambiguous precision rows for manual Wayback verification
│   ├── verify_week_match.py           <- Historical spot-check script (stale/superseded)
│   ├── apply_weights.py               <- [GUARDED] Merges weights into C(t) (WITHDRAWN = True)
│   ├── precedence_test_weighted.py    <- [GUARDED] Exact sign test on weighted series (WITHDRAWN = True)
│   ├── sensitivity_analysis.py        <- [GUARDED] 108-cell & 16-cell sensitivity grids (WITHDRAWN = True)
│   ├── run_production_pipeline.py     <- [GUARDED] Production runner orchestrating stages 1-5 (WITHDRAWN = True)
│   └── test_pipeline_smoketest.py     <- Isolated end-to-end integration smoke test
│
├── data_derived/                      <- Output datasets, tier maps, and audit results (tracked milestones)
│   ├── README.md                      <- Record of derived data files and tracking policies
│   ├── domain_tier_map.csv            <- Master 1,210-domain Jenks tier classifications (Tiers 1, 2, 3)
│   ├── domain_frequency_analysis.csv  <- Domain-level breadth, volume, and metric scores
│   ├── ct_source_results.csv          <- Harvested GDELT ArtList articles across entities
│   ├── ct_source_all.csv              <- Consolidated multi-lane harvested article corpus
│   ├── ct_results_weighted.csv        <- [WITHDRAWN] 6,570-row weighted series showing impulse collapse
│   ├── precedence_comparison.csv      <- Precedence outcomes across raw, weighted, and tier exclusions
│   ├── sensitivity_results.csv        <- [WITHDRAWN] 126-row sensitivity analysis matrix
│   ├── ct_artlist_contrast.csv        <- 263-row contrast-week precision audit batch (78y / 185n)
│   ├── amber_rows_review.csv          <- 27 AMBER precision audit rows with Wayback resolutions (17y / 10n)
│   ├── location_distortion_check.csv  <- Geographic distortion audit data across 22 entities (0d shift)
│   ├── viveka_labeled_export.csv      <- Export of Viveka's labeled article rows
│   ├── merge_diagnostics.txt          <- Logging output from source data merge
│   └── tier_cross_check.txt           <- Cross-validation verification of tier boundaries
│
├── reference/                         <- Non-run reference evidence, sample payloads, and archived JSONs
│   ├── README.md                      <- Index of archived reference artifacts
│   ├── gdelt_artlist_sample_response.json <- Sample raw JSON response from GDELT 2.0 ArtList API
│   └── contrast_collection_2026-08-18/ <- Archived raw GDELT JSON responses for 22 contrast-audit entities
│       ├── README.md
│       └── 01_Cursor.json ... 22_Manus.json
│
├── docs/                              <- Research documentation, decision logs, memos & manuscripts
│   ├── README.md                      <- Documentation directory index
│   ├── project_overview_report.md     <- [THIS FILE] Master research manual & forensic audit report
│   ├── session_log.md                 <- Chronological running log of all daily decisions & code changes
│   ├── RESEARCH_PRIMER.md             <- Comprehensive onboarding guide to the Two-Clock Model
│   ├── tier_methodology.md            <- Detailed mathematical methodology of empirical source tiering
│   ├── withdrawal_notice_2026-10-05.md <- Formal Methodological Withdrawal Notice (advisory record)
│   ├── viveka_review_response_items_1_to_3.md <- Technical audit memo explaining the (1,1,1) failure
│   ├── viveka_review_response_items_4_to_35.md <- Comprehensive triage matrix for review items 4-35
│   ├── viveka_phase4_reconciliation_memo_2026-10-11.md <- Forensic reconciliation memo (8 fixes, 5 questions)
│   ├── viveka_reconciliation_addendum_2026-10-15.md <- Forensic resolution of four specific re-check items
│   ├── standalone_working_paper.md    <- Frozen working paper draft (retained for permanent provenance)
│   ├── source_weighting_research_paper.md <- Standalone research paper authored by Prem Sargara
│   ├── manuscript_section_source_tiering.md <- Draft manuscript section for potential journal insertion
│   ├── declarations_and_credit.md     <- Formal CRediT contributor taxonomy and declarations
│   ├── pre_publication_checklist.md   <- Milestone tracking register before public submission
│   ├── ssrn_publishing_and_licensing_policy.md <- SSRN / Zenodo preprint licensing & dual-deposit guide
│   ├── CHAT_SESSION_2026-09-24.md     <- Archived session transcript
│   ├── CHAT_SESSION_2026-10-01.md     <- Archived session transcript
│   └── CHAT_SESSION_2026-10-05.md     <- Archived session transcript
│
├── figs/                              <- Publication-grade figures (PDF and PNG)
│   ├── fig1_two_clock.pdf             <- Figure 1: The Two-Clock Model Conceptual Architecture
│   ├── fig2_tiers.pdf                 <- Figure 2: Empirical Domain Authority Distribution & Jenks Tiers
│   ├── fig3_impulse.pdf               <- Figure 3: Peak-Week Impulse Truncation & False Temporal Inversion
│   ├── fig3_impulse.png               <- High-resolution raster rendering of Figure 3 (zero overlap)
│   └── fig4_concordance.pdf           <- Figure 4: Concordance Rates & Clopper-Pearson Intervals
│
├── manuscript.tex                     <- Formal LaTeX manuscript of Prem Sargara's research paper
├── manuscript.pdf                     <- Compiled 16-page camera-ready PDF (0 errors, 0 undefined refs)
├── make_figures.py                    <- Matplotlib script generating all publication figures
├── tools/                             <- Standalone build tools
│   └── tectonic.exe                   <- Self-contained, modernized TeX compiler executable
├── .gitignore                         <- Git ignore rules protecting virtualenvs and scratch files
├── LICENSE-CODE.md                    <- MIT open-source license for computational code
├── LICENSE-DATA.md                    <- Creative Commons Attribution 4.0 International for data
└── README.md                          <- Root repository overview and public replication guide
```

---

## 14. Compendium of Mathematical Formulas, Statistical Tests & Logic

### 14.1 The Perception Gap
$$G(t) = S(t) - P(t)$$
* $S(t) \in \mathbb{R}^+$: Calendar time elapsed since structural inception (domain creation / first web capture).
* $P(t) \in \{0, 1, 2, 3, 4\}$: Internal model knowledge score evaluated across foundation model ladder cutoffs.

### 14.2 Operational Citation Ramp
$$t_{\text{ramp}} = \min \left\{ t \;\middle|\; C(t) \ge \max\left(\theta_{\text{pct}} \times \max_{\tau} C(\tau), \, \theta_{\text{floor}}\right) \right\}$$
* Primary Baseline: $\theta_{\text{pct}} = 0.10$ ($10\%$), $\theta_{\text{floor}} \in \{3, 5\}$.
* Robustness Variant: $\theta_{\text{pct}} = 0.20$ ($20\%$).

### 14.3 Perception Onset
$$t_{\text{onset}} = \min \left\{ t \;\middle|\; P(t) \ge \theta_{\text{onset}} \right\}$$
* Primary Baseline: $\theta_{\text{onset}} = 3$ (accurate factual identification).
* Robustness Variant: $\theta_{\text{onset}} = 2$ (emerging recognition; admits DeepSeek).

### 14.4 Temporal Precedence Lead Time
$$\Delta t = t_{\text{onset}} - t_{\text{ramp}}$$
* Precedence holds if $\Delta t > 0$ (citation ramp occurs strictly prior to perception onset).
* Concordance rate:
  $$\text{Concordance} = \frac{\sum_{i=1}^N \mathbb{I}(\Delta t_i > 0)}{N}$$

### 14.5 Exact Two-Sided Binomial Sign Test
Tests the null hypothesis that citation ramp and perception onset dates are temporally uncoupled ($H_0: p = 0.5$):
$$p = 2 \times \sum_{k=x}^n \binom{n}{k} (0.5)^n \quad \text{for } x = \max(k_{\text{precedes}}, n - k_{\text{precedes}})$$
* Baseline Primary ($28/33$): $n = 33, k = 28 \implies \mathbf{p = 6.62 \times 10^{-5}}$.
* Robustness Spec 1 ($23/33$): $n = 33, k = 23 \implies \mathbf{p = 0.0351}$.
* Robustness Spec 2 ($22/34$ Dynamic): $n = 34, k = 22 \implies \mathbf{p = 0.1215}$.
* Robustness Spec 3 ($22/33$ Static): $n = 33, k = 22 \implies \mathbf{p = 0.0801}$.

### 14.6 Clopper-Pearson Exact Confidence Intervals
For an observed success count $k$ out of $n$ trials, the exact $(1 - \alpha)$ binomial confidence interval $[p_L, p_U]$ is derived from the Beta distribution quantiles:
$$p_L = B\left(\frac{\alpha}{2}; \, k, \, n - k + 1\right), \quad p_U = B\left(1 - \frac{\alpha}{2}; \, k + 1, \, n - k\right)$$
* For baseline $28/33$ (84.8%): 95% CI is **$[68.1\%, 94.9\%]$**.
* For withdrawn weighted $13/33$ (39.4%): 95% CI is **$[23.1\%, 57.5\%]$**.

### 14.7 Bivariate Domain Prominence Metric
$$\mathcal{M}_d = \log\left(\text{Breadth}_d \times \text{Volume}_d + 1\right)$$

### 14.8 Goodness of Variance Fit (GVF)
$$\text{GVF} = 1 - \frac{\text{SDAM}}{\text{SDCM}} = 1 - \frac{\sum_{k=1}^K \sum_{i \in \mathcal{C}_k} (\mathcal{M}_i - \bar{\mathcal{M}}_k)^2}{\sum_{i=1}^N (\mathcal{M}_i - \bar{\mathcal{M}})^2}$$

### 14.9 The Dirac Delta Impulse Truncation Failure Mode
When unharvested weeks are zero-filled:
$$C_{\text{weighted}}(t) = C_{\text{peak}} \cdot \delta(t - t_{\text{peak}})$$
$$\lim_{\text{zero-fill}} t_{\text{ramp}} \equiv t_{\text{peak}}$$
$$\Delta t_{\text{weighted}} = t_{\text{onset}} - t_{\text{peak}} \implies \Delta t < 0 \quad (\text{for } t_{\text{peak}} > t_{\text{onset}})$$

### 14.10 The $(1, 1, 1)$ Identity Assertion
$$\text{If } W = [1.0, 1.0, 1.0], \quad \forall t: C_{\text{weighted}}(t) = C_{\text{raw}}(t) \implies t_{\text{ramp, weighted}} \equiv t_{\text{ramp, raw}}$$
$$\text{Assertion: } \sum_{i=1}^N \mathbb{I}\left(t_{\text{ramp, weighted}}^{(i)} \neq t_{\text{ramp, raw}}^{(i)}\right) = 0$$

---

## 15. Pre-Submission Review & Action Checklist

### 15.1 All Pre-Submission Fixes Applied to [`manuscript.tex`](file:///d:/two-clock-source-tiering/manuscript.tex)
* ✅ **Removal of "Dr." Prefix:** Removed all 6 occurrences referencing Viveka Mohan Das (title page, Section 6.2, CRediT, and Acknowledgments), per her explicit instruction that she does not hold a doctorate.
* ✅ **Terminology Sanitization:** Replaced subjective legalistic terms (`forensic`, `formal withdrawal`) with standard academic terminology (`diagnostic`, `correction notice`, `methodological limitation`).
* ✅ **Evidence Bounding:**
  * Replaced speculative claims regarding Cursor/ElevenLabs/Ollama pretraining timing with empirical raw vs. weighted ramp comparisons.
  * Verified and cited syndication percentages (Threads 6x NBC, Operator 4x Nine mastheads, Qwen 5x outlets).
  * Cited geographic distortion audit results (`data_derived/location_distortion_check.csv`).
  * Removed unverified assertions regarding GDELT geographical bias.
* ✅ **Expanded AI Disclosure:** Explicitly disclosed sections, figures, and code routines drafted or formatted with large language model assistance.
* ✅ **Figure 3 Visual Redesign:** Fixed headroom and collision issues in `make_figures.py`, repositioned legends into empty quadrants, and recompiled cleanly.
* ✅ **LaTeX Quality:** Recompiled via Tectonic with **0 errors, 0 undefined references, and 0 overfull boxes** (`manuscript.pdf`, 230 KB).

### 15.2 Final Actions Before Public Submission
1. **Send Final PDF to Viveka Mohan Das:** Share `manuscript.pdf` for formal sign-off on the CRediT author contribution statement and the Section 6.2 quotation (*"asked the decisive question: if all tier weights are set to unity..."*).
2. **Zenodo DOI Verification:** Confirm both deposit records resolve cleanly:
   * Foundational Two-Clock Model: [`10.5281/zenodo.21532575`](https://doi.org/10.5281/zenodo.21532575)
   * Source-Tiering Preprint: [`10.5281/zenodo.25068658`](https://doi.org/10.5281/zenodo.25068658) (GitHub: [`PREMRAJESH/two-clock-source-tiering`](https://github.com/PREMRAJESH/two-clock-source-tiering))
3. **Clean-Clone Test:** Verify that cloning the public GitHub repository into a pristine directory executes `python scripts/reproduce_baseline.py` with 100% pass rate.
4. **SSRN Deposit Policy:** Confirm dual-archiving alignment between SSRN and Zenodo before posting.

---
*Report compiled and maintained by Prem Sargara. Last updated October 25, 2026.*
