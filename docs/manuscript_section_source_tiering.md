> [!WARNING]
> **WITHDRAWAL ADVISORY (2026-10-05):** The weighted numerical results in this document (e.g., Table §3.2, §4 sensitivity grids, and §5 Diffuse Ingestion framing) are formally **WITHDRAWN** due to single-week impulse truncation. The descriptive tier map and baseline methodology specifications stand. See [`docs/withdrawal_notice_2026-10-05.md`](file:///d:/two-clock-source-tiering/docs/withdrawal_notice_2026-10-05.md).

# Empirical Sensitivity of the Two-Clock Dynamic to Source Authority: A Three-Tier Citation Weighting Model

> **Author:** Prem Sargara (building upon the Two-Clock Model of Viveka Mohan Das)  
> **Target Manuscript:** *The Two-Clock Model: Structural Presence and AI Perception of Technology Entities*  
> **Section Scope:** Computational Methodology, Empirical Findings, Sensitivity Analysis & Information Diffusion Dynamics  
> **Repository:** `two-clock-source-tiering` ([https://github.com/PREMRAJESH/two-clock-source-tiering](https://github.com/PREMRAJESH/two-clock-source-tiering)) | **Preprint Zenodo DOI:** [10.5281/zenodo.25068658](https://doi.org/10.5281/zenodo.25068658)

---

## 1. Introduction & The Source-Authority Hypothesis

The baseline Two-Clock Model establishes that the accumulation of third-party web citations $C(t)$ temporally precedes the onset of artificial intelligence perception $P(t)$ across emerging technology entities. In the unweighted baseline, citation ramps lead perception onsets in **28 of 33 testable entities (84.8%)** with a median lead time of **83 days** (exact two-sided sign test, $p = 6.62 \times 10^{-5}$).

However, raw citation counts treat all digital mentions identically—equating an investigative profile in a global newspaper of record with a brief product aggregation snippet on an automated affiliate blog. This methodological baseline leaves open a fundamental theoretical question:

> **The Source-Authority Hypothesis:**  
> Does weighting citation mentions by the institutional authority and reach of the publishing domain strengthen the empirical precedence of $C(t)$ over $P(t)$, or does early perception formation rely upon low-authority, diffuse web signals?

To resolve this question without introducing subjective bias, we implement an empirical source-tiering framework derived from natural clustering in observed media distributions, evaluate weighted precedence across continuous and discrete weighting regimes, and conduct systematic sensitivity sweeps across alternative parameter spaces.

---

## 2. Empirical Tier Formulation & Boundary Optimization

### 2.1 Domain Frequency Metric Formulation
Rather than relying upon qualitative heuristics or commercial domain-authority indices that lack reproducibility, domain tiers are derived directly from the observed bivariate distribution of domain breadth and volume within the GDELT ArtList archive:

$$\text{Authority Metric} = \log\left(\text{Breadth}_d \times \text{Volume}_d\right)$$

where:
* $\text{Breadth}_d$ is the number of distinct technology entities covered by domain $d$ across the sampling window;
* $\text{Volume}_d$ is the total count of recorded articles published by domain $d$ across all tracked entities.

Standardized domain normalization is applied prior to clustering: URL port artifacts (e.g., `:443`) are stripped, protocol prefixes removed, and syndicated subdomains consolidated.

### 2.2 Unsupervised Jenks Natural Breaks Optimization
Domain classification boundaries are established via 1D $k$-means / Jenks natural breaks optimization configured to partition the domain population into three discrete authority tiers while maximizing the Goodness of Variance Fit ($\text{GVF}$):

$$\text{GVF} = 1 - \frac{\text{SDAM}}{\text{SDCM}} \ge 0.70$$

where $\text{SDAM}$ represents the sum of squared deviations from the tier means, and $\text{SDCM}$ represents the sum of squared deviations from the global mean.

Across the empirical corpus of 329 unique normalized publishing domains, the Jenks algorithm converged at natural partition thresholds of $[1.3863, 2.5649]$, yielding:

$$\text{GVF} = 0.9260$$

This substantially exceeds the minimum methodological acceptance threshold of $0.70$, confirming high intra-tier homogeneity and strong inter-tier separation.

### 2.3 Tier Architecture & Empirical Archetypes

| Tier | Empirical Criteria | Domain Archetypes | Domain Count | Weight ($W_{\text{continuous}}$) |
| :---: | :--- | :--- | :---: | :---: |
| **Tier 1** | $\text{Metric} > 2.565$ | National/global outlets of record, primary wire services, institutional portals (*Yahoo News, Times of India, New York Post, Orange County Register*) | 21 (6.4%) | $1.00$ |
| **Tier 2** | $1.386 < \text{Metric} \le 2.565$ | Accredited technology trade press, specialized industry media, major regional dailies (*Wired, Neowin, Deccan Chronicle, WUSA9*) | 61 (18.5%) | $0.50$ |
| **Tier 3** | $\text{Metric} \le 1.386$ | Niche blogs, syndicated affiliates, local media republications, content aggregators (*Mashable, Android Headlines, BGR, Zee News*) | 247 (75.1%) | $0.25$ |

---

## 3. Empirical Results: Precedence Attenuation

### 3.1 Mathematical Specification of Weighted Precedence
For each entity $e$, the weighted citation time-series $C_{\text{weighted}, e}(t)$ is computed by taking the inner product of tier mention vectors and the weighting matrix:

$$C_{\text{weighted}, e}(t) = \sum_{k=1}^{3} w_k \cdot C_{k, e}(t)$$

A citation ramp is identified when weekly citation volume first achieves $10\%$ of peak historical volume (subject to a minimum threshold floor of 3 mentions). Perception onset is identified at the earliest model cutoff date where the mean evaluated perception score $P(t) \ge 3$.

The temporal lead $\Delta t_e$ is defined as:

$$\Delta t_e = t_{\text{onset}, e} - t_{\text{ramp}, e}$$

where $\Delta t_e > 0$ denotes citation precedence, $\Delta t_e < 0$ denotes perception precedence, and statistical significance is evaluated via exact two-sided sign test on the sign vector $\text{sgn}(\Delta t_e)$.

### 3.2 Precedence Test Comparison: Raw Baseline vs. Weighted Regimes

Applying the weighting framework across both the published baseline ($N=33$) and the multi-run consensus cohort ($N=32$) reveals an invariant divergence from raw volumetric counts:

| Analytical Specification | Sample Size ($N$) | Concordance ($\Delta t > 0$) | Concordance Rate | Median Lead ($\Delta t$) | Sign Test ($p$-value) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Published Baseline (Raw, Paper §5.4)** | 33 | 28 / 33 | **84.8%** | **+83 days** | $\mathbf{6.62 \times 10^{-5}}$ |
| **Published Baseline (Source-Tier Weighted)** | 33 | 13 / 33 | **39.4%** | **-51 days** | **$0.296$ (Not Sig.)** |
| **3-Run Consensus Baseline (Raw, Paper §5.5)** | 32 | 27 / 32 | **84.4%** | **+89 days** | $\mathbf{1.13 \times 10^{-4}}$ |
| **3-Run Consensus (Source-Tier Weighted)** | 32 | 12 / 32 | **37.5%** | **-51 days** | **$0.215$ (Not Sig.)** |
| **Binary Exclusion: Tier 1 Only** | 32 | 12 / 32 | **37.5%** | **-51 days** | **$0.215$ (Not Sig.)** |
| **Binary Exclusion: Tier 1 + Tier 2** | 32 | 12 / 32 | **37.5%** | **-51 days** | **$0.215$ (Not Sig.)** |

*Note: In the published v1 baseline ($N=33$), 17 entities are excluded (10 query-precision audit failures + 7 no-onset entities). In the 3-run consensus mean spec ($N=32$, Section 5.5), Windsurf additionally drops into no-onset because its mean perception score maxes out at $2.67 < 3.0$. All testable entities possess complete empirical source-tier data.*

### 3.3 Core Empirical Finding
Weighting citation mentions by source authority does **not** strengthen temporal precedence; rather, it **significantly attenuates** the relationship. Across both specifications:
- Under the published baseline ($N=33$), concordance collapses from $84.8\%$ (28/33) to **$39.4\%$ (13 of 33)**, and median lead drops from $+83$ days to **$-51$ days** ($p = 0.296$).
- Under the 3-run consensus ($N=32$), concordance collapses from $84.4\%$ (27/32) to **$37.5\%$ (12 of 32)**, and median lead shifts from $+89$ days to **$-51$ days** ($p = 0.215$).

Restricting analysis strictly to top-tier institutional outlets (Tier 1 only) or combining Tier 1 and Tier 2 yields identical attenuation ($37.5\%$, $p = 0.215$), confirming that institutional authority filtering removes the leading-edge signal.

---

## 4. Sensitivity Analysis & Robustness Validation

To verify that attenuation is not an artifact of specific threshold choices or weight vector selections, we conducted a systematic multi-dimensional sensitivity analysis across the complete corpus, generating 126 discrete evaluation conditions recorded in `data_derived/sensitivity_results.csv` (108 threshold matrix evaluations, 16 weight ratio sweep cells, and 2 boundary perturbation audits):

### 4.1 Weight Ratio Sweep
We evaluated precedence stability across a $4 \times 4$ grid of 16 alternative weighting vectors $\mathbf{W} = (w_1, w_2, w_3)$ with $w_1 = 1.0$ (fixed), $w_2 \in \{0.25, 0.50, 0.75, 1.00\}$, and $w_3 \in \{0.0, 0.10, 0.25, 0.50\}$:
* Across **all 16 tested parameter combinations**, concordance remained strictly invariant at **$39.4\%$ (13 of 33, $p = 0.300$)**.
* The precedence attenuation finding is thus completely invariant across the entire viable weight parameter space, holding whether low-tier sources are eliminated ($w_3 = 0.0$) or moderately down-weighted ($w_3 = 0.25$).

### 4.2 Boundary Perturbation Audit
To test sensitivity to cluster cutoffs, tier partition boundaries were shifted by $\pm 10\%$ in metric value:
* **Boundary Shift Up (+10%):** 4 domains reassigned (representing $0.7\%$ of article volume) $\to$ Precedence concordance remained identical at **$13/33$ ($39.4\%$, $p = 0.296$)**, median lead $-51$ days.
* **Boundary Shift Down (-10%):** 202 domains reassigned (representing $13.9\%$ of article volume) $\to$ Precedence concordance remained identical at **$13/33$ ($39.4\%$, $p = 0.296$)**, median lead $-51$ days.

### 4.3 High-Precision Subset Cross-Check
Restricting evaluation to the subset of entities achieving unambiguous disambiguation precision (`PASS` on the query audit; $N=12$) produced an identical pattern: raw concordance of $72.7\%$ ($8/11$) attenuates to $27.3\%$ ($3/11$, $p = 0.227$) under source weighting.

### 4.4 Perception Multi-Run Repeat Stability Cross-Check
To verify that onset dates are not sensitive to LLM evaluation variance, the analysis was replicated against the 3-run repeat evaluation dataset ([`inputs_frozen/pt_pilot_results_merged.csv`](file:///d:/two-clock-source-tiering/inputs_frozen/pt_pilot_results_merged.csv), $N=250$ cell evaluations across 50 entities, Krippendorff's $\alpha = 0.95$, Zenodo Record [10.5281/zenodo.22970684](https://doi.org/10.5281/zenodo.22970684)). Evaluated against consensus mean perception scores ($\bar{P}(t) \ge 3.0$), raw precedence concordance remained invariant at **84.4% (27 of 32)**, confirming measurement stability across independent model evaluations.

### 4.5 Threshold Grid Matrix (Table 2 Mirror)
Across the 108 threshold matrix evaluations (3 ramp thresholds $\{5\%, 10\%, 20\%\} \times 3$ onset thresholds $\{P \ge 2, P \ge 3, P \ge 4\} \times 4$ count series across the full cohort, PASS-only, and no-capped subsets), attenuation remains consistent: weighted concordance rates range from $27.3\%$ to $42.3\%$, with no threshold combination reversing the attenuation pattern.

---

## 5. Discussion: The Diffuse Ingestion Hypothesis & Syndication Dynamics

The attenuation of temporal precedence under source weighting demonstrates that early citation ramps are carried by Tier 2 and Tier 3 media rather than Tier 1 institutional outlets. To explain why this attenuation occurs, we synthesize the observed empirical dynamics into an explanatory framework:

```
[Entity Launch / Inception]
            │
            ▼
┌───────────────────────────────────────┐
│     Tier 3 & Tier 2 Early Signal      │  <-- Earliest temporal citation ramp
│ (Niche Tech Blogs, Regional Affiliates│      (Captured by raw C(t), leads P(t) by ~83d)
│      Product Aggregators, Forums)     │
└───────────────────┬───────────────────┘
                    │
                    ▼
┌───────────────────────────────────────┐
│        AI Web Crawl Ingestion         │  <-- Hypothesized LLM pre-training scrape window
│   (Models absorb early diffuse text)  │      (P(t) reaches onset score >= 3)
└───────────────────┬───────────────────┘
                    │
                    ▼
┌───────────────────────────────────────┐
│       Tier 1 Institutional Media      │  <-- Lags perception onset by ~100d
│ (Global Newspapers, Wire Summaries,   │      (Down-weighting T2/T3 destroys early signal)
│       National Broadcast Outlets)     │
└───────────────────────────────────────┘
```

1. **Diffuse Early Coverage:**  
   Emerging technology entities are first covered by niche trade journals, developer communities, and specialized technology blogs. This diffuse coverage forms the genuine leading edge of the citation ramp $C(t)$.
2. **Institutional Latency:**  
   Tier 1 legacy publications exhibit substantial editorial latency. National outlets typically cover technology entities only after they achieve mainstream commercial scale or public controversy—often months after the entity has already been indexed in large web crawls and internalized by LLMs.
3. **Syndication Cascades:**  
   High-volume wire stories (e.g., AFP, Reuters) duplicate rapidly across local syndication networks (e.g., BLOX CMS affiliates). While syndication amplifies raw volume, down-weighting these syndication echoes delays the detected ramp date, causing the measured citation clock to lag behind model perception.
4. **The Diffuse Ingestion Hypothesis:**  
   While our non-parametric sign test directly demonstrates the temporal displacement of citation ramps under domain weighting, the causal mechanism linking web publication to internal LLM representations represents an explanatory hypothesis rather than a direct empirical observation of training data. Large language model pre-training corpora (e.g., Common Crawl, RefinedWeb) crawl the open web indiscriminately. We hypothesize that models internalize entity knowledge from the broad, long-tail distribution of digital text well before legacy institutional mastheads publish authoritative coverage.

---

## 6. Open Science, Data and Code Availability

In alignment with open science and FAIR research data standards:
* **Primary Data Archive:** The domain tier maps, normalized frequency tables, weighted weekly time series, and sensitivity grid outputs developed in this study are openly available on GitHub ([https://github.com/PREMRAJESH/two-clock-source-tiering](https://github.com/PREMRAJESH/two-clock-source-tiering)) under a Creative Commons Attribution 4.0 International license ([CC-BY-4.0](file:///d:/two-clock-source-tiering/LICENSE-DATA.md)); the preprint is archived on Zenodo ([https://doi.org/10.5281/zenodo.25068658](https://doi.org/10.5281/zenodo.25068658)).
* **Computational Pipeline:** Complete Python replication scripts (`build_tier_map.py`, `apply_weights.py`, `precedence_test_weighted.py`, `sensitivity_analysis.py`) are versioned on GitHub under the [MIT License](file:///d:/two-clock-source-tiering/LICENSE-CODE.md).
* **Deterministic Execution:** The entire analysis pipeline executes deterministically with zero stochastic parameters:
  ```bash
  python scripts/build_tier_map.py
  python scripts/apply_weights.py
  python scripts/precedence_test_weighted.py
  python scripts/sensitivity_analysis.py
  ```
