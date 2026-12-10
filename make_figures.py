#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_figures.py - Generate publication figures for manuscript.tex
Updated: fixed Fig1 delta-t annotation overlaps; Fig2 updated counts/breaks;
         Fig4 legend/label overlap fixed.
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

os.makedirs("figs", exist_ok=True)

# Global styling for elegance
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.labelsize": 10,
    "axes.titlesize": 11,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "figure.titlesize": 12,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

# ==============================================================================
# Figure 1: Two-Clock Temporal System Schematic
# Fix: bounded vlines; non-overlapping labels with clean backgrounds
# ==============================================================================
def make_fig1():
    fig, ax = plt.subplots(figsize=(8.0, 4.4), dpi=300)

    # Time axis
    t = np.linspace(0, 100, 500)

    # Timeline points
    t_S = 10      # Structural inception S(t)
    t_ramp = 30   # Citation ramp
    t_onset = 55  # AI Perception onset P(t)
    t_peak = 80   # Peak media volume

    # Synthetic citation curve
    c_curve = 5 * np.exp(-((t - 30)/10)**2) + 38 * np.exp(-((t - 80)/12)**2)
    ax.plot(t, c_curve, color="#2b5c8f", lw=2, label="Citation Volume $C(t)$", zorder=3)
    ax.fill_between(t, 0, c_curve, color="#2b5c8f", alpha=0.10, zorder=2)

    # Draw timeline line at y=0
    ax.axhline(0, color="#1f2933", lw=1.0, alpha=0.6, zorder=1)

    y_bracket1 = -4.5
    y_bracket2 = -12.0

    idx_ramp = int(t_ramp * 5)
    idx_peak = np.argmax(c_curve)

    # Bounded vertical reference lines: NEVER cut across text labels or past brackets
    ax.vlines(t_ramp, y_bracket1, c_curve[idx_ramp], color="#2b5c8f", linestyle="--", lw=1.2, alpha=0.8, zorder=2)
    ax.vlines(t_onset, y_bracket2, 0, color="#2e7d32", linestyle="--", lw=1.2, alpha=0.8, zorder=2)
    ax.vlines(t[idx_peak], y_bracket2, c_curve[idx_peak], color="#e67e22", linestyle=":", lw=1.2, alpha=0.9, zorder=2)

    # Key timeline marker points
    ax.scatter([t_S], [0], color="#d9534f", s=65, zorder=5)
    ax.scatter([t_ramp], [c_curve[idx_ramp]], color="#2b5c8f", s=60, zorder=5)
    ax.scatter([t_onset], [0], color="#2e7d32", s=65, zorder=5)
    ax.scatter([t[idx_peak]], [c_curve[idx_peak]], color="#e67e22", s=60, zorder=5)

    # ---- Structural inception S(t) ----
    ax.annotate(
        "Structural Inception $S(t)$",
        xy=(t_S, 0), xytext=(t_S + 2, 24),
        arrowprops=dict(arrowstyle="->", color="#d9534f", lw=1.1,
                        connectionstyle="arc3,rad=-0.15"),
        fontsize=8, ha="left", va="bottom", color="#a94442", weight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="none", alpha=0.9)
    )

    # ---- Citation ramp ----
    ax.annotate(
        "$t_{\\mathrm{ramp}}$\n(10% of peak)",
        xy=(t_ramp, c_curve[idx_ramp]), xytext=(t_ramp, 16),
        arrowprops=dict(arrowstyle="->", color="#2b5c8f", lw=1.1),
        fontsize=8, ha="center", va="bottom", color="#2b5c8f", weight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="none", alpha=0.9)
    )

    # ---- AI Perception onset P(t) ----
    ax.annotate(
        "AI Perception Onset $P(t) \\geq 3$",
        xy=(t_onset, 0), xytext=(t_onset, 20),
        arrowprops=dict(arrowstyle="->", color="#2e7d32", lw=1.1),
        fontsize=8, ha="center", va="bottom", color="#2e7d32", weight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="none", alpha=0.9)
    )

    # ---- Peak volume ----
    ax.text(
        t[idx_peak], c_curve[idx_peak] + 1.8,
        "$t_{\\mathrm{peak}}$\n(Peak volume)",
        color="#d35400", fontsize=8, ha="center", va="bottom", weight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="none", alpha=0.9)
    )

    # ---- True lead-time bracket (above x-axis, high up) ----
    ax.annotate("", xy=(t_ramp, y_bracket1), xytext=(t_onset, y_bracket1),
                arrowprops=dict(arrowstyle="<->", color="#2e7d32", lw=1.4))
    ax.text((t_ramp + t_onset) / 2, y_bracket1 - 3.0,
            r"$\Delta t > 0$  (Citation ramp leads onset; median $+83$ d)",
            color="#2e7d32", fontsize=7.5, ha="center", va="top", weight="bold",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none", alpha=0.9))

    # ---- Artifactual bracket (below true bracket, separate) ----
    ax.annotate("", xy=(t_onset, y_bracket2), xytext=(t[idx_peak], y_bracket2),
                arrowprops=dict(arrowstyle="<->", color="#c0392b", lw=1.4))
    ax.text((t_onset + t[idx_peak]) / 2, y_bracket2 - 3.0,
            r"$\Delta t_{\mathrm{peak}} < 0$  (Impulse artifact; median $-51$ d)",
            color="#c0392b", fontsize=7.5, ha="center", va="top", weight="bold",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none", alpha=0.9))

    ax.set_xlim(-2, 104)
    ax.set_ylim(-20, 50)
    ax.set_xlabel("Entity Lifecycle Timeline (Weeks)", labelpad=6)
    ax.set_ylabel("Citation Volume $C(t)$")
    ax.set_yticks([0, 10, 20, 30, 40])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Clean legend showing only the curve
    curve_handle = plt.Line2D([0], [0], color="#2b5c8f", lw=2, label="Citation Volume $C(t)$")
    ramp_handle  = plt.Line2D([0], [0], color="#2b5c8f", lw=1.2, ls="--", label="$t_{\\mathrm{ramp}}$ (valid)")
    peak_handle  = plt.Line2D([0], [0], color="#e67e22", lw=1.2, ls=":",  label="$t_{\\mathrm{peak}}$ (artifact)")
    ax.legend(handles=[curve_handle, ramp_handle, peak_handle],
              loc="upper left", frameon=False, fontsize=8)

    plt.tight_layout(pad=1.0)
    plt.savefig("figs/fig1_two_clock.pdf", bbox_inches="tight")
    plt.savefig("figs/fig1_two_clock.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated figs/fig1_two_clock.pdf and figs/fig1_two_clock.png")

# ==============================================================================
# Figure 2: Size of the Three Coverage Tiers (1,239 domains — updated)
# ==============================================================================
def make_fig2():
    # CORRECTED counts: Jenks [1.3863, 3.0445], GVF=0.8729, N=1,239
    fig, ax = plt.subplots(figsize=(5.5, 3.4), dpi=300)

    tiers = [
        "Tier 3\n($\\mathcal{M}_d < 1.386$)",
        "Tier 2\n($1.386 \\leq \\mathcal{M}_d < 3.045$)",
        "Tier 1\n($\\mathcal{M}_d \\geq 3.045$)"
    ]
    counts = [598, 445, 196]   # CORRECTED
    total = 1239               # CORRECTED
    shares = [c / total * 100 for c in counts]
    colors = ["#90a4ae", "#455a64", "#1f2933"]

    bars = ax.bar(tiers, counts, color=colors, width=0.55,
                  edgecolor="#263238", lw=1)

    for bar, count, share in zip(bars, counts, shares):
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, yval + 12,
                f"{count:,}\n({share:.1f}%)",
                ha="center", va="bottom", fontsize=9, weight="bold", color="#1f2933")

    ax.set_ylabel("Number of Unique Publishing Domains")
    ax.set_ylim(0, 780)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.3)

    plt.tight_layout()
    plt.savefig("figs/fig2_tiers.pdf", bbox_inches="tight")
    plt.close()
    print("Generated figs/fig2_tiers.pdf")

# ==============================================================================
# ==============================================================================
# Figure 3: Synthetic Illustration of Impulse Truncation
# Fix: stop vertical lines below bracket; clear labels; non-overlapping legends
# ==============================================================================
def make_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 5.0), dpi=300, sharey=True)

    weeks = np.arange(1, 31)
    np.random.seed(42)
    base_signal = 3 * np.exp(-((weeks - 8)/3)**2) + 18 * np.exp(-((weeks - 22)/4)**2)
    noise = np.random.poisson(lam=0.5, size=len(weeks))
    full_counts = np.maximum(0, np.round(base_signal + noise)).astype(int)

    t_onset = 15   # Perception onset at week 15
    t_peak  = 22   # Peak at week 22

    ramp_val = max(0.10 * np.max(full_counts), 3)
    t_ramp = weeks[np.where(full_counts >= ramp_val)[0][0]]

    max_bar = float(np.max(full_counts))   # ~18
    y_br    = max_bar + 5.0    # bracket arrow level (~23)
    y_label = y_br + 1.5       # text label above arrow (~24.5)
    y_max   = y_br + 7.5       # axis ceiling (~30.5)

    # ─── Panel (a): Full longitudinal series ──────────────────────────────────
    ax1.bar(weeks, full_counts, color="#2b5c8f", width=0.65, alpha=0.82,
            label="Citation counts $C(t)$", zorder=2)
    
    # Draw vertical reference lines only up to y_br so they NEVER cut across text labels
    ax1.vlines(t_ramp, 0, y_br, color="#2e7d32", linestyle="--", lw=1.6,
               label=rf"Ramp $t_{{\mathrm{{ramp}}}}$ (Wk {t_ramp})", zorder=3)
    ax1.vlines(t_onset, 0, y_br, color="#e67e22", linestyle="-",  lw=1.6,
               label=rf"Onset $t_{{\mathrm{{onset}}}}$ (Wk {t_onset})", zorder=3)
    ax1.vlines(t_peak, 0, max_bar + 1.5, color="#c0392b", linestyle=":",  lw=1.4,
               label=rf"Peak $t_{{\mathrm{{peak}}}}$ (Wk {t_peak})", zorder=3)

    # Bracket arrow connecting ramp and onset
    ax1.annotate("", xy=(t_ramp, y_br), xytext=(t_onset, y_br),
                 arrowprops=dict(arrowstyle="<->", color="#2e7d32",
                                 lw=1.6, mutation_scale=12))
    ax1.text((t_ramp + t_onset) / 2, y_label,
             r"$\Delta t > 0$  (Precedence holds)",
             ha="center", va="bottom", fontsize=8.5, weight="bold", color="#2e7d32")

    ax1.set_title("(a) Full Longitudinal Series", fontsize=10.5, weight="bold", pad=10)
    ax1.set_xlabel("Calendar Week $t$", labelpad=6)
    ax1.set_ylabel("Weekly Citation Volume", labelpad=6)
    ax1.set_ylim(0, y_max)
    ax1.set_xlim(0, 31)
    
    # Legend placed in upper left (under the bracket, weeks 1-5 where bars are <= 2)
    ax1.legend(loc="upper left", bbox_to_anchor=(0.02, 0.72), frameon=True, framealpha=0.95,
               fontsize=7.8, handlelength=1.6, labelspacing=0.35,
               borderpad=0.5, edgecolor="#cccccc")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # ─── Panel (b): Single-week harvested impulse ─────────────────────────────
    single_counts = np.zeros_like(full_counts)
    single_counts[weeks == t_peak] = full_counts[weeks == t_peak]

    ax2.bar(weeks, single_counts, color="#c0392b", width=0.65, alpha=0.82,
            label="Single-week impulse (peak only)", zorder=2)
    
    # Vertical lines stopping at bracket height
    ax2.vlines(t_onset, 0, y_br, color="#e67e22", linestyle="-",  lw=1.6,
               label=rf"Onset $t_{{\mathrm{{onset}}}}$ (Wk {t_onset})", zorder=3)
    ax2.vlines(t_peak, 0, y_br, color="#c0392b", linestyle="--", lw=1.6,
               label=rf"Ramp $\equiv$ Peak (Wk {t_peak})", zorder=3)

    # Bracket connecting onset and peak
    ax2.annotate("", xy=(t_onset, y_br), xytext=(t_peak, y_br),
                 arrowprops=dict(arrowstyle="<->", color="#c0392b",
                                 lw=1.6, mutation_scale=12))
    ax2.text((t_onset + t_peak) / 2, y_label,
             r"$\Delta t < 0$  (Artifactual inversion)",
             ha="center", va="bottom", fontsize=8.5, weight="bold", color="#c0392b")

    ax2.set_title("(b) Single-Week Harvest (Zero-Filled)", fontsize=10.5, weight="bold", pad=10)
    ax2.set_xlabel("Calendar Week $t$", labelpad=6)
    ax2.set_xlim(0, 31)
    
    # Legend in upper left — clean open canvas (zero bars at weeks 1-21)
    ax2.legend(loc="upper left", bbox_to_anchor=(0.02, 0.72), frameon=True, framealpha=0.95,
               fontsize=7.8, handlelength=1.6, labelspacing=0.35,
               borderpad=0.5, edgecolor="#cccccc")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.5, w_pad=2.5)
    plt.savefig("figs/fig3_impulse.pdf", bbox_inches="tight")
    plt.savefig("figs/fig3_impulse.png", dpi=200, bbox_inches="tight")
    plt.close()
    print("Generated figs/fig3_impulse.pdf and figs/fig3_impulse.png")

# ==============================================================================
# Figure 4: Concordance Rate with Clopper-Pearson Intervals
# Fix: clearly mark artifact bars as Withdrawn; move legend to upper right;
#      prevent label crowding and axis collisions
# ==============================================================================
def make_fig4():
    fig, ax = plt.subplots(figsize=(7.6, 4.2), dpi=300)

    # Labels explicitly reflect valid baseline vs withdrawn artifacts
    specs = [
        "Raw Baseline\n(Valid, $N=33$)",
        "Weighted\n(Artifact; Withdrawn\n$N=33$)",
        "Raw Consensus\n(Valid, $N=32$)",
        "Weighted / Binary\n(Artifact; Withdrawn\n$N=32$)"
    ]
    rates   = [84.8, 39.4, 84.4, 37.5]
    ci_low  = [68.1, 22.9, 67.2, 21.1]
    ci_high = [94.9, 57.9, 94.7, 56.3]

    yerr = [
        [r - lo for r, lo in zip(rates, ci_low)],
        [hi - r  for r, hi in zip(rates, ci_high)]
    ]

    colors = ["#2e7d32", "#c0392b", "#388e3c", "#d32f2f"]
    hatches = ["", "//", "", "//"]  # Distinct cross-hatch for withdrawn artifact bars

    bars = ax.bar(specs, rates, yerr=yerr, capsize=5, color=colors, width=0.52,
                  edgecolor="#1f2933", lw=1.1, alpha=0.88, hatch=hatches,
                  error_kw=dict(lw=1.2, capthick=1.2, ecolor="#1f2933"))

    # Null hypothesis reference line
    null_line = ax.axhline(50, color="#78909c", linestyle="--", lw=1.2,
                           label="Null hypothesis ($\\pi = 0.50$)")

    # Bar labels: rate and 95% CI clearly stacked above error bars
    for i, (bar, rate, lo, hi) in enumerate(zip(bars, rates, ci_low, ci_high)):
        x = bar.get_x() + bar.get_width() / 2
        is_withdrawn = (i % 2 == 1)
        rate_str = f"{rate:.1f}%" + ("*" if is_withdrawn else "")
        label_color = "#991b1b" if is_withdrawn else "#1f2933"
        ax.text(x, hi + 2.5, rate_str,
                ha="center", va="bottom", fontsize=8.5, weight="bold", color=label_color)
        ax.text(x, hi + 7.0, f"[{lo:.1f}, {hi:.1f}]",
                ha="center", va="bottom", fontsize=7.2, color="#546e7a")

    # Annotate valid baseline precedence cleanly
    ax.annotate(
        "Precedence\nholds ($p < 10^{-3}$)",
        xy=(0, 84.8), xytext=(0.55, 103),
        fontsize=7.8, ha="center", color="#2e7d32", weight="bold",
        arrowprops=dict(arrowstyle="->", color="#2e7d32", lw=1.1,
                        connectionstyle="arc3,rad=-0.15")
    )

    # Custom legend elements cleanly placed in upper right quadrant (free of bars)
    valid_patch = mpatches.Patch(facecolor="#2e7d32", edgecolor="#1f2933", label="Valid published baseline")
    withdrawn_patch = mpatches.Patch(facecolor="#c0392b", hatch="//", edgecolor="#1f2933",
                                     label="*Impulse artifact (withdrawn)")
    ax.legend(handles=[valid_patch, withdrawn_patch, null_line],
              loc="upper right", frameon=True, framealpha=0.95,
              fontsize=8.0, edgecolor="#cccccc")

    ax.set_ylabel("Concordance Rate (% $\\Delta t > 0$)", labelpad=6)
    ax.set_ylim(0, 122)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle=":", alpha=0.35)

    plt.tight_layout(pad=1.2)
    plt.savefig("figs/fig4_concordance.pdf", bbox_inches="tight")
    plt.savefig("figs/fig4_concordance.png", dpi=200, bbox_inches="tight")
    plt.close()
    print("Generated figs/fig4_concordance.pdf and figs/fig4_concordance.png")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("All 4 figures generated successfully in figs/")

