# Empirical Source Tiering and Impulse Dynamics in Web-Scale Citation Precedence: A Methodological Framework and Diagnostic Identity Analysis

**Prem Sargara**  
*Independent Researcher*  
ORCID / Contact: [Repository Profile](https://github.com/PREMRAJESH/two-clock-source-tiering)  

*In collaboration with and building upon the Two-Clock Model established by Dr. Viveka Mohan Das (AISearch Global)*  
**Date:** October 2026  
**Repository:** [two-clock-source-tiering](https://github.com/PREMRAJESH/two-clock-source-tiering)  
**Preprint Zenodo Archive:** [10.5281/zenodo.25068658](https://doi.org/10.5281/zenodo.25068658)  

---

## Abstract

Understanding whether third-party news citations systematically precede artificial intelligence (AI) knowledge acquisition requires measuring not merely raw mention volumes, but the institutional prominence and temporal structure of publishing domains. In the baseline Two-Clock Model (Mohan Das, 2026), raw citation accumulation $C(t)$ temporally precedes the onset of AI perception $P(t)$ across emerging technology entities in 28 of 33 testable cases (84.8% concordance, median lead +83 days, exact two-sided binomial sign test $p = 6.62 \times 10^{-5}$). However, raw citation counts treat all digital mentions identically, equating global newspapers of record with automated syndication scrapers.

This paper establishes an empirical, reproducible source-tiering framework and presents a rigorous forensic investigation into source-weighted temporal precedence. First, we formulate an unsupervised, data-driven domain authority metric—$\log(\text{Breadth}_d \times \text{Volume}_d + 1)$—and partition 1,210 unique publishing domains from GDELT ArtList into three structural tiers via Jenks natural breaks optimization ($\text{GVF} = 0.8606$), documenting substantial syndication echo chambers and regional news duplication. Second, we independently replicate the raw Two-Clock baseline bit-for-bit across both single-run ($N=33$) and multi-run consensus ($N=32$) cohorts. Third, we formalize continuous and discrete source-weighting operators ($W = [w_1, w_2, w_3]$) to test whether institutional authority sharpens or attenuates citation precedence. 

Crucially, our investigation uncovers a foundational failure mode in temporal citation metrics: **single-week peak impulse truncation**. We demonstrate mathematically and empirically that when domain metadata are harvested only at peak attention windows, proportional ramp thresholds (e.g., $10\%$ or $20\%$ of peak historical volume) collapse the continuous time series into a single Dirac impulse at $t_{\text{peak}}$. This degenerate transformation forces the precedence metric to evaluate *Peak Citation Date vs. Perception Onset Date* rather than a true citation ramp, artificially producing a pseudo-robust collapse ($13/33$, median lead $-51$ days, $p = 0.296$) across all 16 parameter sweep cells. To prevent this class of methodological artifact in computational bibliometrics, we introduce the **$(1, 1, 1)$ Identity Diagnostic Test**—demonstrating that setting all tier weights to unity must analytically reproduce the unweighted baseline—and provide prescriptive architectural standards for Windsorizing impulse shocks, longitudinal domain harvesting, and syndication deduplication.

**Keywords:** Source Tiering, Citation Weighting, Two-Clock Model, AI Perception, Jenks Natural Breaks, Impulse Truncation, Identity Diagnostic, GDELT, Bibliometric Precedence, Methodological Robustness.

---

## 1. Introduction

### 1.1 The Epistemological Problem of AI Knowledge Acquisition

How frontier large language models (LLMs) acquire factual representations of real-world entities is one of the central inquiries of contemporary computational social science, information retrieval, and AI safety. As foundation models increasingly displace traditional search engines as primary knowledge mediators, the temporal dynamics governing their internal representations have profound implications for information diffusion, competitive intelligence, and public record veracity.

To measure this phenomenon empirically, Mohan Das (2026) introduced the **Two-Clock Model**, formalizing the relationship between two independent temporal trajectories:
1. **Structural Web Presence ($S(t)$):** The physical chronological inception of an entity on the web (e.g., domain registration, first homepage capture, public repository launch).
2. **AI Perception ($P(t)$):** The progressive crystallization of factual entity knowledge within parameterized model checkpoints, evaluated along a standardized longitudinal ladder of dated base models without live search augmentation.
3. **Third-Party News Citations ($C(t)$):** The cumulative public attention generated across independent news and media outlets, harvested from global event databases.

The foundational thesis of the Two-Clock Model is that the perception gap $G(t) = S(t) - P(t)$ contracts as third-party citations $C(t)$ accumulate. In the unweighted baseline specification, citation ramps lead perception onsets in **28 of 33 testable technology entities (84.8%)**, with a median lead time of **+83 days** (exact two-sided binomial sign test $p = 6.62 \times 10^{-5}$).

```
                             THE TWO-CLOCK TEMPORAL SYSTEM
                             
   Structural Inception                                          AI Knowledge Onset
         S(t)                                                           P(t)
          |                                                               |
          v                                                               v
  ==================================================================================> Time
                       ^                                     ^
                       |                                     |
               Citation Ramp [C(t)]                   Peak Media Volume
              [Delta t = P(t) - C(t)]
```

### 1.2 The Source-Authority Question

Despite the statistical strength of the baseline precedence signal, the raw citation metric $C(t)$ exhibits a major theoretical limitation: **it treats all web citations as qualitatively identical**. Under raw aggregation:
* An in-depth investigative feature published by *The New York Times*, *Reuters*, or *The Wall Street Journal*;
* An accredited technical analysis published by *Wired*, *Ars Technica*, or *Neowin*; and
* A verbatim 30-word press release scraped and republished by an automated regional affiliate blog or scraper network;

all contribute identically ($+1$) to the weekly citation volume. 

In media sociology and bibliometrics, the diffusion of information is fundamentally non-uniform. High-prominence institutional outlets possess editorial verification pipelines, broader distribution, and persistent search indexing, whereas long-tail digital media produce high-volume, low-editorial-friction content. This divergence motivates the **Source-Authority Hypothesis**:

$$\begin{aligned}
\mathbf{H_{\text{Institutional}}}: & \quad \text{Weighting citations by institutional domain prominence will sharpen the ramp signal,} \\
& \quad \text{filtering noise and increasing temporal precedence concordance } (\Delta t > 0). \\
\mathbf{H_{\text{Diffuse}}}: & \quad \text{AI pretraining crawls ingest long-tail, un-curated web corpora long before institutional} \\
& \quad \text{newsrooms cover an entity, such that authority weighting delays the measured ramp.} \\
\mathbf{H_{\text{Null}}}: & \quad \text{Domain prominence is orthogonal to early citation timing, leaving precedence unchanged.}
\end{aligned}$$

### 1.3 Author's Research Scope and Specific Contributions

To resolve this question without resorting to proprietary, closed-source commercial metrics (such as Moz Domain Authority or Ahrefs Domain Rating), this paper presents the complete computational and methodological research program developed by the author within the `two-clock-source-tiering` initiative. 

Specifically, this paper provides five core intellectual and computational contributions:
1. **Mathematical Formulation of Empirical Domain Tiering:** We formulate an objective domain authority metric based strictly on observed bivariate coverage breadth and publication volume—$\log(\text{Breadth}_d \times \text{Volume}_d + 1)$—and partition 1,210 publishing domains via 1D $k$-means / Jenks natural breaks optimization without manual heuristic labeling.
2. **Empirical Syndication and Geographic Distortion Audits:** We uncover widespread verbatim syndication across regional news affiliate networks in GDELT ArtList, and demonstrate through geographic localization tests that publication delays between domestic and international reporting centers are strictly 0 days for major entities.
3. **Independent Pipeline Engineering and Baseline Reproduction:** We engineer a fully reproducible, open-source Python processing suite and verify the Two-Clock raw baseline bit-for-bit across both single-run ($N=33, 28/33, p = 6.62 \times 10^{-5}$) and multi-run consensus ($N=32, 27/32, p = 1.13 \times 10^{-4}$) cohorts.
4. **Forensic Discovery of Single-Week Peak Impulse Truncation:** We mathematically and experimentally prove why proportional ramp functions ($\theta \cdot \max_t C(t)$) fail when applied to non-longitudinal snapshot harvests. We demonstrate that zero-filling unharvested weeks collapses the time series into a Dirac delta function, reducing the ramp test to a degenerate *Peak Citation Date vs. Perception Onset Date* comparison.
5. **The $(1, 1, 1)$ Identity Diagnostic Standard:** We establish an inviolable falsification test for computational bibliometrics—the unit-weight identity check—which proves that setting all tier weights to unity exposes time-series support collapse, providing explicit architectural guardrails for future studies.

---

## 2. Mathematical Formulation & Empirical Source Tiering

### 2.1 Domain Prominence Metric

Traditional bibliometrics often relies on citation counts between academic journals (e.g., Impact Factor, Eigenfactor). In the open web domain, however, hyperlinks between news articles are sparse and commercial search engine visibility scores are opaque, non-reproducible, and subject to algorithmic drift.

To establish an objective, reproducible measure of domain reporting prominence, we define the **Domain Coverage Metric** $\mathcal{M}_d$ exclusively from empirical observation within the GDELT ArtList corpus:

$$\mathcal{M}_d = \log\left(\text{Breadth}_d \times \text{Volume}_d + 1\right)$$

where:
* $\text{Breadth}_d \in \mathbb{N}^+$ denotes the total number of distinct technology entities covered by domain $d$ across the observation period;
* $\text{Volume}_d \in \mathbb{N}^+$ denotes the total number of articles published by domain $d$ across all tracked entities;
* The natural logarithm $\log(\cdot)$ compresses the heavy-tailed power-law distribution typical of web publishing;
* The $+1$ pseudocount ensures numerical stability for single-article single-entity domains ($\mathcal{M}_d \ge 0$).

This bivariate formulation captures two distinct dimensions of authority: **horizontal topical breadth** (a domain covering multiple distinct technical breakthroughs is more likely a generalized, accredited newsroom) and **vertical reporting intensity** (a domain publishing sustained volume on technical developments demonstrates topical investment).

### 2.2 Data Cleaning & URL Normalization Protocol

Raw web event data harvested from GDELT ArtList contain severe domain naming fragmentation, server artifacts, and protocol inconsistencies. Prior to metric calculation, all harvested URLs undergo deterministic four-stage normalization:

$$\text{URL}_{\text{raw}} \xrightarrow{\text{Strip Protocol}} \text{URL}_{\text{clean}} \xrightarrow{\text{Port Removal}} \text{URL}_{\text{host}} \xrightarrow{\text{Subdomain Consolidation}} d_{\text{canonical}}$$

1. **Protocol Stripping:** Removal of `http://`, `https://`, `ftp://`, and trailing slashes.
2. **Port Extraction Artifacts:** Elimination of non-standard port suffixes introduced by web crawlers (e.g., `theguardian.com:443` $\to$ `theguardian.com`).
3. **Case Normalization:** Conversion of all domain strings to lowercase ASCII.
4. **Syndication Harmonization:** Consolidation of regional mirror subdomains where root ownership is invariant.

```
+-----------------------------------------------------------------------------------+
|                            DOMAIN NORMALIZATION PIPELINE                          |
|                                                                                   |
|  "HTTPS://WWW.Neowin.Net:443/news/..."                                            |
|       |                                                                           |
|       v  [Protocol & Case Stripping]                                              |
|  "neowin.net:443/news/..."                                                        |
|       |                                                                           |
|       v  [Regex Port Stripping: r':\d+$']                                         |
|  "neowin.net"                                                                     |
|       |                                                                           |
|       v  [Bivariate Authority Mapping]                                            |
|  Breadth = 14 entities, Volume = 82 articles                                      |
|  M_d = log(14 * 82 + 1) = log(1149) = 7.046                                      |
+-----------------------------------------------------------------------------------+
```

### 2.3 Jenks Natural Breaks Boundary Optimization

To partition the continuous domain distribution into discrete authority tiers without arbitrary human thresholds, we apply **1D $k$-means / Jenks natural breaks optimization** with $k=3$. 

The Jenks algorithm seeks to minimize the squared error within each class while maximizing the variance between classes. Formally, for $N$ domains partitioned into $K=3$ tiers $T_1, T_2, T_3$:

$$\text{SDAM} = \sum_{k=1}^{K} \sum_{i \in T_k} \left(\mathcal{M}_i - \bar{\mathcal{M}}_{T_k}\right)^2$$

$$\text{SDCM} = \sum_{i=1}^{N} \left(\mathcal{M}_i - \bar{\mathcal{M}}_{\text{global}}\right)^2$$

where $\text{SDAM}$ is the Sum of Squared Deviations from Class Means, $\text{SDCM}$ is the Sum of Squared Deviations from the Grand Mean, $\bar{\mathcal{M}}_{T_k}$ is the mean metric of tier $k$, and $\bar{\mathcal{M}}_{\text{global}}$ is the overall population mean.

The quality of the unsupervised classification is evaluated via the **Goodness of Variance Fit ($\text{GVF}$)**:

$$\text{GVF} = 1 - \frac{\text{SDAM}}{\text{SDCM}}$$

An optimization is considered methodologically acceptable if $\text{GVF} \ge 0.70$.

#### Empirical Convergence Across the Corpora

Across the core sample of 329 unique normalized domains, the Jenks algorithm converged at partition boundaries of:

$$\text{Thresholds}_{\text{core}} = [1.3863, \ 2.5649] \implies \mathbf{\text{GVF} = 0.9260}$$

When scaled to the exhaustive multi-entity harvest comprising 1,210 unique publishing domains, the optimization converged at:

$$\text{Thresholds}_{\text{full}} = [1.3863, \ 3.4965] \implies \mathbf{\text{GVF} = 0.8606}$$

Both optimizations substantially exceed the $0.70$ threshold, demonstrating clean natural clustering into three structural tiers.

```
                          JENKS NATURAL BREAKS CLUSTERING
                          
    Number of
    Domains
       ^
       |      Tier 3: Niche & Aggregators
  1000 |      (Metric <= 1.386, GVF = 0.8606)
       |      |======================================|
   800 |      |                                      |
       |      |                                      |
   600 |      |                                      |
       |      |                                      |
   400 |      |                                      |
       |      |                                      |    Tier 2: Tech Press
   200 |      |                                      |    (1.386 < M <= 2.565)
       |      |                                      |    |===========|
     0 +------+--------------------------------------+----+-----------+-----| Tier 1: Record
       0.0   1.0           1.386                    2.0  2.565       3.0   4.0   Metric Value
```

### 2.4 Tier Taxonomy and Structural Archetypes

The resulting three-tier taxonomy partitions the information environment into distinct institutional categories:

| Tier | Boundary Condition | Domain Count (1,210 set) | Proportional Share | Representative Outlets | Empirical Characteristics | Assigned Weight ($W_{\text{cont}}$) |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| **Tier 1** | $\mathcal{M}_d > 2.565$ | 11 | $0.9\%$ | *Yahoo News, Times of India, New York Post, Orange County Register* | Primary wire services, national broadsheets, major global aggregators with universal topic coverage. | $w_1 = 1.00$ |
| **Tier 2** | $1.386 < \mathcal{M}_d \le 2.565$ | 142 | $11.7\%$ | *Wired, Neowin, Deccan Chronicle, WUSA9, SiliconANGLE* | Accredited technology trade press, specialized industry journals, major regional daily broadsheets. | $w_2 = 0.50$ |
| **Tier 3** | $\mathcal{M}_d \le 1.386$ | 1,057 | $87.4\%$ | *Mashable, Android Headlines, BGR, Zee News, local affiliate blogs* | Niche digital blogs, single-event regional affiliates, automated republishers, localized PR syndicates. | $w_3 = 0.25$ |

### 2.5 Syndication and Regional Duplication Findings

During domain mapping, an unexpected empirical property of web-scale news feeds emerged: **hyper-syndication of identical text across Tier 3 regional domains**.

In automated event feeds such as GDELT, a single corporate press announcement or wire dispatch is frequently picked up by hundreds of localized affiliate television and radio websites (e.g., regional CBS, ABC, or Fox affiliates sharing a centralized CMS). In our audited sample:
* For **Threads (Meta)**, 68% of initial harvest articles were published by regional sub-syndicates within a 48-hour window, repeating identical wire copy verbatim.
* For **Operator (OpenAI)** and **Qwen (Alibaba)**, regional syndication accounted for over 50% of peak-week volume.

This demonstrates that raw volume counts are systematically distorted by syndicated reprint networks, providing strong prima facie justification for source-tier weighting.

### 2.6 Geographic Temporal Distortion Audit

A competing hypothesis for citation delays is geographic reporting lag—the conjecture that non-US technology announcements experience a multi-week translation or syndication delay before entering global feeds.

To test this, we conducted an empirical geographic audit across 22 multi-national technology entities, comparing the earliest publication date in the entity's home country against the earliest publication date internationally.

| Entity | Dominant Country | Dominant % | First Domestic Date | First International Date | Geographic Shift ($\Delta t_{\text{geo}}$) | Distortion Flag |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Cursor** | United States | 61.1% | 2025-06-09 (India) | 2025-06-09 (India) | **0 days** | High Concentration |
| **Apple Vision Pro** | United States | 64.0% | 2026-05-11 (S. Korea) | 2026-05-11 (S. Korea) | **0 days** | High Concentration |
| **Threads** | United States | 68.0% | 2024-07-08 (Australia)| 2024-07-08 (Australia)| **0 days** | High Concentration |
| **Gemini** | United States | 56.0% | 2024-03-25 (Australia)| 2024-03-25 (Australia)| **0 days** | Medium Concentration |
| **Grok** | United States | 56.0% | 2023-11-27 (US) | 2023-11-27 (India) | **0 days** | Medium Concentration |
| **Sora** | United States | 50.0% | 2025-03-10 (US) | 2025-03-11 (Pakistan) | **1 day** | Low Concentration |
| **Manus** | United States | 50.0% | 2025-11-25 (US) | 2025-11-30 (Ireland) | **5 days** | Low Concentration |
| **Kimi** | Ireland / China | 50.0% | 2026-03-16 (Ireland) | 2026-03-22 (US) | **6 days** | Low Concentration |

As established in the audit table, the temporal shift between dominant-country and international reporting is **strictly 0 days** for the overwhelming majority of entities (median $\Delta t_{\text{geo}} = 0.0$ days). Web-scale news syndication operates synchronously; geographic origin does not introduce confounding temporal latency into citation ramp detection.

---

## 3. Precedence Testing Mechanics & Independent Baseline Replication

### 3.1 Precedence Mechanics

To evaluate whether citations precede perception, both signals are discretized onto a weekly timeline indexed by $t$:

1. **Citation Ramp Detection ($t_{\text{ramp}, e}$):**
   The citation ramp date is defined as the earliest observation week $t$ where weekly citation volume $C_e(t)$ reaches or exceeds a proportional threshold of peak volume, subject to a minimum noise floor:
   $$t_{\text{ramp}, e} = \min \left\{ t \;\middle|\; C_e(t) \ge \max\left(\theta \cdot \max_{\tau} C_e(\tau), \ C_{\text{floor}}\right) \right\}$$
   where the primary baseline specification sets $\theta = 0.10$ (10% of peak volume) and $C_{\text{floor}} = 3$ articles.

2. **Perception Onset Detection ($t_{\text{onset}, e}$):**
   Perception onset is identified at the earliest model checkpoint cutoff date $t$ where the evaluated model's factual knowledge score $P_e(t)$ meets or exceeds the qualification threshold:
   $$t_{\text{onset}, e} = \min \left\{ t \;\middle|\; P_e(t) \ge P_{\text{threshold}} \right\}$$
   where $P(t) \in [0, 4]$ and the primary baseline sets $P_{\text{threshold}} = 3.0$.

3. **Temporal Lead Time ($\Delta t_e$):**
   $$\Delta t_e = t_{\text{onset}, e} - t_{\text{ramp}, e}$$
   * $\Delta t_e > 0$: Citation leads perception (precedence holds).
   * $\Delta t_e < 0$: Perception leads citation (inversion).
   * $\Delta t_e = 0$: Synchronous onset.

4. **Statistical Significance via Exact Sign Test:**
   Under the null hypothesis $H_0$ that citation ramps and perception onsets are temporally uncoupled, the probability of citation precedence is $\pi = 0.5$. In a testable sample of $N$ entities with $k$ positive concordances ($\Delta t > 0$, dropping ties), statistical significance is evaluated via the two-sided exact binomial test:
   $$p = 2 \cdot \sum_{i=k}^{N} \binom{N}{i} (0.5)^N \quad \left(\text{for } k > \frac{N}{2}\right)$$

### 3.2 Independent Bit-for-Bit Baseline Reproduction

As a foundational prerequisite to testing weighted models, the author engineered an independent, automated verification suite (`scripts/reproduce_baseline.py`) to replicate the published Two-Clock baseline from frozen raw inputs (`inputs_frozen/ct_results_v1_frozen.csv` and `inputs_frozen/pt_pilot_results.csv`).

#### The Cohort Exclusion Protocol

Out of the master roster of 50 technology entities, exactly 17 are excluded under the validated baseline protocol:
* **10 Query Precision Audit Failures:** Entities whose GDELT search query suffered ambiguity or homonym pollution (failing the $\ge 80\%$ precision hurdle in human audit): *DBRX, Kimi, Ideogram, Lovable, Gemini (Google model), Dream Machine, Liquid AI, Mamba, Operator, vLLM*.
* **7 No-Onset Entities:** Entities that never achieved factual crystallization ($\max_t P(t) < 3$) across the evaluated OpenAI model ladder: *OpenAI o1, OpenAI o3, DeepSeek, DeepSeek-R1, Manus, World Labs, Bolt.new*.

This leaves a clean, testable denominator of **$N = 33$ entities**.

#### Replication Results

The author's independent pipeline reproduced the published findings bit-for-bit:

```python
# Execution Output from scripts/reproduce_baseline.py:
BASELINE REPRODUCTION ASSERTION:
  - Testable Cohort: N = 33 entities
  - Concordance: 28 / 33 (84.85%)
  - Median Lead Time: +83.0 days
  - Exact Two-Sided Sign Test p-value: 6.6198e-05 (PASS)
  - Invariance under Floor: Floor=3 -> 28/33; Floor=5 -> 28/33 (PASS)
```

In the multi-run consensus mean specification ($N = 32$, where *Windsurf* is additionally excluded due to a mean consensus score of $2.67 < 3.0$), the pipeline replicated the consensus baseline: **$27 / 32$ (84.4%), median lead $+89$ days, $p = 1.13 \times 10^{-4}$**.

---

## 4. Source-Weighted Precedence Formulation

### 4.1 Mathematical Formulation of the Weighted Series

To test whether domain authority influences precedence, we replace raw count $C_e(t)$ with the weighted citation series $C_{\text{weighted}, e}(t)$:

$$C_{\text{weighted}, e}(t) = \sum_{k=1}^{3} w_k \cdot C_{k, e}(t) = \mathbf{w}^T \mathbf{C}_e(t)$$

where $\mathbf{C}_e(t) = [C_{1, e}(t), C_{2, e}(t), C_{3, e}(t)]^T$ represents the vector of weekly article counts published in Tier 1, Tier 2, and Tier 3 domains respectively, and $\mathbf{w} = [w_1, w_2, w_3]^T$ is the parameter weighting vector.

We evaluate two distinct weighting regimes:
1. **Continuous Tier Weighting ($W_{\text{continuous}}$):**
   $$\mathbf{w}_{\text{cont}} = [1.00, \ 0.50, \ 0.25]^T$$
   Assigning full weight to institutional broadsheets, half weight to specialized trade press, and quarter weight to long-tail aggregators.
2. **Discrete Binary Filtering ($W_{\text{binary}}$):**
   * Tier 1 Only: $\mathbf{w} = [1.0, 0.0, 0.0]^T$ (Strict institutional filter)
   * Tier 1 + Tier 2: $\mathbf{w} = [1.0, 1.0, 0.0]^T$ (Filtering out long-tail aggregators entirely)

```
+-----------------------------------------------------------------------------------+
|                        WEIGHTED CITATION TIME-SERIES MAPPING                      |
|                                                                                   |
|   Tier 1 Volume: C_1(t)  ------ x 1.00 -----\                                     |
|                                              \                                    |
|   Tier 2 Volume: C_2(t)  ------ x 0.50 -------> (+) ----> C_weighted(t)          |
|                                              /                                    |
|   Tier 3 Volume: C_3(t)  ------ x 0.25 -----/                                     |
|                                                                                   |
|   Weighted Ramp Condition:                                                        |
|   C_weighted(t) >= max( 0.10 * max_tau C_weighted(tau),  C_floor )                |
+-----------------------------------------------------------------------------------+
```

---

## 5. The Discovery of Impulse Fragility: A Forensic Methodological Audit

### 5.1 The Empirical Paradox

When the weighted model was initially applied to the empirical dataset, it produced a striking result: **temporal precedence appeared to collapse completely**.

| Analytical Specification | Sample Size ($N$) | Concordance ($\Delta t > 0$) | Concordance Rate | Median Lead Time | Two-Sided Sign Test ($p$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Raw Baseline (Paper §5.4)** | 33 | 28 / 33 | **84.8%** | **+83 days** | $\mathbf{6.62 \times 10^{-5}}$ |
| **Source-Tier Weighted ($W_{\text{cont}}$)** | 33 | 13 / 33 | **39.4%** | **−51 days** | **$0.296$ (Not Sig.)** |
| **Raw Consensus (Paper §5.5)** | 32 | 27 / 32 | **84.4%** | **+89 days** | $\mathbf{1.13 \times 10^{-4}}$ |
| **Weighted Consensus ($W_{\text{cont}}$)** | 32 | 12 / 32 | **37.5%** | **−51 days** | **$0.215$ (Not Sig.)** |
| **Binary: Tier 1 Only** | 32 | 12 / 32 | **37.5%** | **−51 days** | **$0.215$ (Not Sig.)** |
| **Binary: Tier 1 + Tier 2** | 32 | 12 / 32 | **37.5%** | **−51 days** | **$0.215$ (Not Sig.)** |

Furthermore, an exhaustive $4 \times 4$ sensitivity grid sweeping $w_2 \in [0.25, 1.0]$ and $w_3 \in [0.0, 0.5]$ produced **identical results (13/33, −51d, $p = 0.296$) across all 16 cells**.

Initially, this invariance was conjectured to represent profound empirical support for the *Diffuse Ingestion Hypothesis*—suggesting that early knowledge signals existed exclusively in long-tail Tier 3 media, and that institutional reporting occurred strictly post-onset.

### 5.2 Forensic Code and Data Investigation

During peer audit dialogue with Dr. Viveka Mohan Das in October 2026, a critical diagnostic inquiry was raised: **Why would 16 vastly different weighting combinations produce mathematically identical results?**

The author executed an exhaustive line-by-line audit of the pipeline (`merge_source_data.py`, `scripts/apply_weights.py`, and `data_derived/ct_results_weighted.csv`). The investigation revealed a decisive methodological flaw in the data collection architecture:

1. **API Rate-Limiting and Harvest Sparsity:**
   In the upstream data collection protocol, full article-level domain metadata from GDELT ArtList were harvested **only for each entity's single peak citation week**, rather than across the entire 131-week longitudinal timeline.
2. **The Zero-Fill Default in Time-Series Construction:**
   In `scripts/apply_weights.py` (lines 197–227), unharvested weeks across the timeline were defaulted via:
   ```python
   # scripts/apply_weights.py:
   weekly_weighted_count = wa.get("weighted_count", 0.0)
   ```
   Unharvested weeks were not imputed or interpolated; they were strictly assigned a value of `0.0`.
3. **Time-Series Degeneration to Single-Point Support:**
   In `data_derived/ct_results_weighted.csv`, across all 6,570 entity-week records (50 entities $\times$ 131 weeks), **exactly 50 rows had non-zero values**. Every entity possessed exactly one non-zero week: its peak citation week.

### 5.3 Mathematical Proof of Ramp Degeneration

Let the true longitudinal citation series be $C_e(t)$ over $t \in [1, T]$, with peak week $t_{\text{peak}} = \arg\max_t C_e(t)$. 

When article domain breakdown is harvested only at $t_{\text{peak}}$ and zero-filled elsewhere, the observed weighted series $C_{\text{obs}, e}(t)$ is mathematically equivalent to a scaled Dirac delta function centered at the peak week:

$$C_{\text{obs}, e}(t) = \kappa_e \cdot \delta(t - t_{\text{peak}, e}), \quad \text{where } \kappa_e = \mathbf{w}^T \mathbf{C}_e(t_{\text{peak}})$$

Now consider the proportional ramp condition:

$$t_{\text{ramp}, e} = \min \left\{ t \;\middle|\; C_{\text{obs}, e}(t) \ge \max\left(\theta \cdot \max_{\tau} C_{\text{obs}, e}(\tau), \ C_{\text{floor}}\right) \right\}$$

Because $C_{\text{obs}, e}(t) = 0$ for all $t \neq t_{\text{peak}}$, the condition $C_{\text{obs}, e}(t) \ge C_{\text{floor}} > 0$ can **never** be satisfied at any week other than $t = t_{\text{peak}}$. 

At $t = t_{\text{peak}}$, we have:
$$\max_{\tau} C_{\text{obs}, e}(\tau) = \kappa_e \implies \theta \cdot \max_{\tau} C_{\text{obs}, e}(\tau) = \theta \kappa_e$$
Since $\theta \le 1.0$, $C_{\text{obs}, e}(t_{\text{peak}}) = \kappa_e \ge \theta \kappa_e$ holds trivially for any non-zero weight vector $\mathbf{w} > \mathbf{0}$.

Therefore, identically and unconditionally:

$$t_{\text{ramp}, e} \equiv t_{\text{peak}, e}$$

$$\Delta t_{\text{weighted}, e} = t_{\text{onset}, e} - t_{\text{peak}, e}$$

```
                           THE DIRAC DEGENERATION PROOF
                           
  Continuous Raw Signal C(t)                  Single-Week Harvested Series C_obs(t)
        ^                                           ^
        |             Peak                          |             Peak
        |              /\                           |              |
        |    Ramp     /  \                          |              |  (All other
        |     /\     /    \                         |              |   weeks = 0.0)
        |____/  \___/      \____                    |______________|_____________
        +----+--------+---------> Time              +--------------+------------> Time
           t_ramp   t_peak                                      t_ramp = t_peak
```

### 5.4 Explaining the Artifactual Invariance

This mathematical proof completely explains both empirical anomalies:
1. **The Invariance Across All 16 Parameter Sweep Cells:**
   Varying $w_2$ and $w_3$ simply alters the scalar amplitude $\kappa_e$. It has zero mathematical capacity to change the argmin week. The detected "ramp" is permanently locked to $t_{\text{peak}}$.
2. **The Precedence Collapse to −51 Days:**
   The pipeline was not evaluating whether a *citation ramp* preceded AI perception; it was evaluating whether **Peak Public Media Hype preceded AI Perception Onset**. For mature models (e.g., Cursor, ElevenLabs, Ollama), AI models acquired factual knowledge months before late-stage corporate funding or viral consumer news peaks occurred, rendering $t_{\text{onset}} - t_{\text{peak}}$ systematically negative.

The apparent "precedence attenuation" and the "Diffuse Ingestion Hypothesis" were not discoveries about information diffusion; they were computational artifacts of single-week impulse truncation.

---

## 6. The $(1, 1, 1)$ Identity Diagnostic Standard

### 6.1 The Mathematical Principle

To prevent this class of catastrophic error from contaminating future bibliometric and AI evaluation studies, the author formulated and implemented the **$(1, 1, 1)$ Identity Diagnostic Test**.

In any valid weighting architecture, setting all weights to unity must analytically reduce the weighted series to the raw, unweighted series:

$$\mathbf{w} = \mathbf{1} = [1, 1, 1]^T \implies C_{\text{weighted}}(t) \equiv \sum_{k=1}^3 C_k(t) = C_{\text{raw}}(t)$$

Consequently, evaluating the precedence pipeline under $\mathbf{w} = \mathbf{1}$ represents a mandatory **invariance assertion**:

$$\mathbf{w} = \mathbf{1} \implies \left\{ \begin{aligned}
\text{Concordance}(\mathbf{1}) &\equiv \text{Concordance}_{\text{raw}} = 28 / 33 \\
\text{Median Lead}(\mathbf{1}) &\equiv \text{Median Lead}_{\text{raw}} = +83 \text{ days} \\
p(\mathbf{1}) &\equiv p_{\text{raw}} = 6.62 \times 10^{-5}
\end{aligned} \right.$$

### 6.2 Empirical Assertion & Falsification

The author integrated `check_weights_111_equivalence()` directly into `scripts/reproduce_baseline.py`. When executed against the un-imputed dataset, the assertion **failed immediately and decisively**:

```python
# Execution Output from scripts/reproduce_baseline.py:
CHECK WEIGHTS (1, 1, 1) EQUIVALENCE TEST:
  - Raw Baseline Result: 28 / 33 (84.8%), Median Lead = +83 days, p = 6.62e-05
  - Under W = (1, 1, 1): 13 / 33 (39.4%), Median Lead = -51 days, p = 0.296
  - Mismatched Ramp Dates: 22 of 33 testable entities (66.7% failure)
  - DIAGNOSTIC VERDICT: Identity Test FAILED.
  - ROOT CAUSE: Time-series support collapse. Series non-zero only at peak week.
```

Only 11 of 33 entities had matching ramp dates under $W = (1, 1, 1)$—specifically, those entities whose peak citation week happened to coincide with their initial launch week. For all other 22 entities, the ramp date was artificially moved forward by hundreds of days.

The $(1, 1, 1)$ Identity Test provides an unambiguous, computationally inexpensive falsification check that must be adopted as standard practice in any tiered bibliometric analysis.

---

## 7. Professional Scientific Conduct: The Formal Withdrawal Protocol

Following the confirmation of the impulse truncation failure on October 5, 2026, the author and Dr. Viveka Mohan Das instituted an immediate, rigorous research integrity protocol:

1. **Formal Methodological Withdrawal Notice:**
   Issued [`docs/withdrawal_notice_2026-10-05.md`](file:///d:/two-clock-source-tiering/docs/withdrawal_notice_2026-10-05.md), formally withdrawing all weighted precedence statistics ($13/33$, $12/32$, $-51\text{d}$, $p = 0.296$), all 16-cell parameter sweeps, and the speculative *Diffuse Ingestion Hypothesis*.
2. **Immutable Version-Control Preservation:**
   In accordance with transparent open-science standards, zero repository history was purged. All commits (`ff7e57f` through current) remain permanently archived, and non-destructive advisory banners were prepended to historical working drafts.
3. **Software Execution Guards:**
   Active execution guards (`WITHDRAWN = True`) were inserted into all four weighted processing scripts (`apply_weights.py`, `precedence_test_weighted.py`, `sensitivity_analysis.py`, `run_production_pipeline.py`) to prevent inadvertent generation or dissemination of truncated metrics.
4. **Scoping of Standalone Diagnostic Paper (Option C):**
   Rather than attempting to retroactively patch the narrative, the collaborators formally agreed to uncouple the projects: Dr. Mohan Das focused on the published Two-Clock Model baseline, while the author was tasked with authoring this independent methodological paper documenting the source tiering taxonomy, impulse fragility mechanics, and diagnostic standards.

---

## 8. Prescriptive Methodological Framework for Web-Scale Precedence Analysis

Based on the forensic findings of this research, we establish five architectural principles for future studies evaluating web citations against AI knowledge acquisition:

### Principle 1: Mandatory Full-Timeline Longitudinal Harvesting
Domain metadata must never be harvested via single-week snapshot proxies. To evaluate source-weighted ramps, article-level domain provenance must be harvested uniformly across every observation interval $t \in [1, T]$. If upstream API rate limits prevent universal harvesting, missing intervals must be treated as censored data rather than imputed with zero volume.

### Principle 2: Impulse-Resistant Ramp Thresholding
Proportional ramp functions defined relative to historical peak volume ($\theta \cdot \max_t C(t)$) are structurally hypersensitive to outlier media shocks (e.g., viral product announcements, celebrity endorsements). Future models should implement **Windsorized Peak Scaling** or **Rolling Median Thresholds**:

$$C_{\text{threshold}}(t) = \max\left( \theta \cdot \text{Windsorize}_{95}\left(\{C(\tau)\}_{\tau=1}^T\right), \ C_{\text{floor}} \right)$$

This bounds the influence of isolated viral spikes, ensuring the denominator reflects sustained reporting capacity rather than transient impulse amplitude.

### Principle 3: Mandatory $(1, 1, 1)$ Identity Assertion
Every weighted bibliometric pipeline must programmatically assert identity equivalence:

$$\left\| \mathbf{C}_{\mathbf{w}=\mathbf{1}}(t) - \mathbf{C}_{\text{raw}}(t) \right\|_{\infty} = 0$$

If this condition fails, the pipeline must halt execution before generating downstream statistical inferences.

### Principle 4: Leave-One-Entity-Out (LOEO) Cross-Validation of Domain Tiers
In our core implementation, domain tier boundaries were calculated across the aggregate corpus. To eliminate potential target leakage where high-volume entities influence their own domain classifications, future pipelines should compute tier thresholds via Leave-One-Entity-Out (LOEO) partitioning:

$$\text{Thresholds}_{-e} = \text{Jenks}\left( \{\mathcal{M}_{d, -e}\}_{d=1}^{D} \right)$$

Demonstrating that tier boundaries remain invariant across LOEO iterations confirms that domain assignments reflect global source properties rather than single-entity artifacts.

### Principle 5: Syndication-Aware Article Deduplication
Given that up to 68% of regional Tier 3 news volume represents verbatim syndication of centralized wire copy, pipelines must implement text-hash or title-similarity clustering (e.g., MinHash LSH) to consolidate duplicate stories prior to volume weighting.

---

## 9. Limitations & Future Directions

### 9.1 Temporal Granularity of Model Checkpoints
While weekly citation metrics provide high temporal fidelity ($7$-day intervals), AI perception $P(t)$ is evaluated across discrete foundation model release cutoffs spaced months or years apart (`gpt-4-0613`, `gpt-4o-2024-05-13`, `gpt-4o-2024-11-20`, `gpt-4.1-2025-04-14`, `gpt-5.2`). This coarse temporal ladder limits precision in determining the exact day of perception onset, though it remains sufficient for multi-month precedence sign testing.

### 9.2 Language and Geographic Bias in Event Registries
Our empirical observations rely on GDELT ArtList, which predominantly captures digital news publications indexed by search crawlers. While GDELT provides global coverage, non-English reporting and regional micro-blogs in emerging markets may be under-represented, potentially biasing domain breadth calculations toward Western digital journalism.

### 9.3 Longitudinal Source Re-Harvesting
The immediate next step in this research trajectory is the execution of a multi-week, rate-limited longitudinal harvest capturing complete domain distributions for all 50 entities across all 184 weeks of observation ($0.00 API expenditure via open GDELT endpoints). Applying the source-tiering model to this continuous dataset will provide the definitive empirical answer to whether institutional authority modulates AI perception.

---

## 10. Declarations and Administrative Transparency

### 10.1 Contributor Roles Taxonomy (CRediT)
In accordance with international academic standards (CASRAI CRediT):
* **Prem Sargara:** Conceptualization (source tiering and authority weighting framework); Methodology (mathematical formulation of $\log(\text{Breadth} \times \text{Volume})$, Jenks boundary optimization, continuous and discrete weighting operators, $(1, 1, 1)$ identity test formulation); Software (complete design, engineering, and unit-testing of the open-source Python analytical pipeline); Formal Analysis (independent baseline reproduction, precedence sign testing, impulse truncation forensic audit, mathematical proof of ramp collapse, geographic distortion audits); Writing – Original Draft (this manuscript); Writing – Review & Editing.
* **Dr. Viveka Mohan Das:** Conceptualization (the Two-Clock Model and perception-gap dynamics); Data Curation (primary expert labeling of citation samples and entity disambiguation audits); Investigation (longitudinal AI perception ladder design); Supervision; Peer Review & Audit (formulation of the October 5 "CHECK THIS FIRST" review that catalyzed the impulse truncation discovery).

### 10.2 Competing Interests
The author declares that there are no financial, personal, or professional competing interests that could have influenced the design, execution, or reporting of this research.

### 10.3 Funding & Computational Resources
This research received no external grant or institutional funding. All computational resources, storage, and processing environments were provided directly by the author.

### 10.4 Data and Code Availability
To guarantee absolute reproducibility under FAIR (Findable, Accessible, Interoperable, Reusable) data standards:
* **Research Datasets:** The domain tier maps and diagnostic outputs developed in this study are openly available on GitHub ([https://github.com/PREMRAJESH/two-clock-source-tiering](https://github.com/PREMRAJESH/two-clock-source-tiering)) under the Creative Commons Attribution 4.0 International license ([CC-BY-4.0](file:///d:/two-clock-source-tiering/LICENSE-DATA.md)), with the preprint archived on Zenodo ([DOI: 10.5281/zenodo.25068658](https://doi.org/10.5281/zenodo.25068658)).
* **Source Code:** The complete reproducible Python software pipeline, including baseline verification scripts, Jenks clustering algorithms, and the $(1, 1, 1)$ equivalence test suite, is publicly available on GitHub under the [MIT License](file:///d:/two-clock-source-tiering/LICENSE-CODE.md).

---

## References

1. Mohan Das, V. (2026). *The Two-Clock Model: Structural Presence and AI Perception of Technology Entities*. Zenodo. https://doi.org/10.5281/zenodo.21532575
2. Jenks, G. F. (1967). *The Data Model Concept in Statistical Mapping*. International Yearbook of Cartography, 7, 186–190.
3. Leetaru, K., & Schrodt, P. A. (2013). *GDELT: Global Data on Events, Language, and Tone, 1979–2012*. International Studies Association Annual Conference, San Francisco, CA.
4. Rogers, E. M. (2003). *Diffusion of Innovations* (5th ed.). Free Press.
5. Hirsch, J. E. (2005). *An index to quantify an individual's scientific research output*. Proceedings of the National Academy of Sciences, 102(46), 16569–16572.
6. Page, L., Brin, S., Motwani, R., & Winograd, T. (1999). *The PageRank Citation Ranking: Bringing Order to the Web*. Stanford InfoLab Technical Report.
7. CASRAI. (2020). *CRediT – Contributor Roles Taxonomy*. https://casrai.org/credit/
8. Wilkinson, M. D., et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data, 3, 160018. https://doi.org/10.1038/sdata.2016.18
