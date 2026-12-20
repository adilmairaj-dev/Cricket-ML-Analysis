"""Cricket Data Visualization - Charts for All 10 Questions.

Uses Matplotlib and Seaborn to generate clean, presentation-ready PNG charts
for Q1 through Q10 from the CSV outputs in `OUTPUT OF EACH-10-QUESTIONS IN EXCEL/`
and the raw dataset in `ORIGINAL-DATASET/teams_clean.csv`.

Usage:
    python visualization/generate_charts.py
"""

from pathlib import Path
import re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend so it runs cleanly anywhere
import matplotlib.pyplot as plt
import seaborn as sns

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
DATASET_PATH = PROJECT_ROOT / "ORIGINAL-DATASET" / "teams_clean.csv"
OUTPUT_CSV_DIR = PROJECT_ROOT / "OUTPUT OF EACH-10-QUESTIONS IN EXCEL"
CHARTS_DIR = SCRIPT_DIR

# Global styling
sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "#FAFBFD",
    "axes.edgecolor": "#D0D7DE",
    "grid.color": "#E6EAF0",
    "font.size": 10,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
})

TEAM_FIXES = {
    "Afganistan": "Afghanistan",
    "Netherland": "Netherlands",
    "Zimbawe": "Zimbabwe",
}
NAME_CORRUPTION_FIXES = {
    "KamIndiau": "Kamindu",
    "LorCanada": "Lorcan",
    "JatIndiaer": "Jatinder",
    "RavIndiara": "Ravindra",
    "LIndiae": "Linde",
    "MilIndia": "Milind",
}


def clean_player(name: str) -> str:
    text = str(name)
    for bad, good in NAME_CORRUPTION_FIXES.items():
        text = text.replace(bad, good)
    text = text.replace("(c)", "").replace("†", "").strip()
    return re.sub(r"\s+", " ", text)


def save_fig(fig: plt.Figure, filename: str) -> None:
    out_path = CHARTS_DIR / filename
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_path.name}")


def plot_q1() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q1_top10_runs.csv").iloc[::-1]
    fig, ax = plt.subplots(figsize=(10.5, 6))
    colors = sns.color_palette("Blues_d", len(df))
    bars = ax.barh(df["Player"], df["Runs"], color=colors, edgecolor="none")
    for bar, (_, row) in zip(bars, df.iterrows()):
        ax.text(
            bar.get_width() + 5,
            bar.get_y() + bar.get_height() / 2,
            f"{int(row['Runs'])}  (SR {row['SR']:.1f})",
            va="center",
            fontsize=9.5,
            fontweight="semibold",
            color="#1F2937",
        )
    ax.set_xlim(0, df["Runs"].max() * 1.24)
    ax.set_xlabel("Total Runs Scored")
    ax.set_title("Q1: Top 10 Batsmen by Total Runs Scored", pad=12)
    sns.despine(left=True, bottom=True)
    save_fig(fig, "q1_top10_runs.png")


def plot_q2() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q2_top10_strike_rate.csv").iloc[::-1]
    fig, ax = plt.subplots(figsize=(10.5, 6))
    colors = sns.color_palette("Oranges_d", len(df))
    bars = ax.barh(df["Player"], df["SR"], color=colors)
    for bar, (_, row) in zip(bars, df.iterrows()):
        ax.text(
            bar.get_width() + 2.5,
            bar.get_y() + bar.get_height() / 2,
            f"{row['SR']:.2f}  ({int(row['Runs'])} off {int(row['Balls'])}b)",
            va="center",
            fontsize=9,
            fontweight="semibold",
            color="#1F2937",
        )
    ax.set_xlim(0, df["SR"].max() * 1.28)
    ax.set_xlabel("Strike Rate (Runs per 100 Balls)")
    ax.set_title("Q2: Top 10 Players by Strike Rate (Min 50 Balls Faced)", pad=12)
    sns.despine(left=True, bottom=True)
    save_fig(fig, "q2_top10_strike_rate.png")


def plot_q3() -> None:
    fours = pd.read_csv(OUTPUT_CSV_DIR / "q3_top_fours.csv").iloc[::-1]
    sixes = pd.read_csv(OUTPUT_CSV_DIR / "q3_top_sixes.csv").iloc[::-1]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    b1 = ax1.barh(fours["Player"], fours["Fours"], color="#2563EB")
    for bar, val in zip(b1, fours["Fours"]):
        ax1.text(val + 0.6, bar.get_y() + bar.get_height() / 2, f"{int(val)}", va="center", fontweight="bold")
    ax1.set_xlim(0, fours["Fours"].max() * 1.18)
    ax1.set_xlabel("Total Fours (4s)")
    ax1.set_title("Top 5 Players — Most Fours")

    b2 = ax2.barh(sixes["Player"], sixes["Sixes"], color="#DC2626")
    for bar, val in zip(b2, sixes["Sixes"]):
        ax2.text(val + 0.35, bar.get_y() + bar.get_height() / 2, f"{int(val)}", va="center", fontweight="bold")
    ax2.set_xlim(0, sixes["Sixes"].max() * 1.18)
    ax2.set_xlabel("Total Sixes (6s)")
    ax2.set_title("Top 5 Players — Most Sixes")

    fig.suptitle("Q3: Players with the Most Fours and Most Sixes", fontsize=15, fontweight="bold", y=1.03)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    save_fig(fig, "q3_top_fours_and_sixes.png")


def plot_q4() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q4_team_wins.csv").iloc[::-1]
    fig, ax = plt.subplots(figsize=(10.5, 8))
    norm = plt.Normalize(0, 100)
    cmap = sns.color_palette("viridis", as_cmap=True)
    colors = [cmap(norm(p)) for p in df["WinPct"]]

    bars = ax.barh(df["Team"], df["Wins"], color=colors)
    for bar, (_, row) in zip(bars, df.iterrows()):
        ax.text(
            bar.get_width() + 0.12,
            bar.get_y() + bar.get_height() / 2,
            f"{int(row['Wins'])}/{int(row['Matches'])}  ({row['WinPct']:.0f}%)",
            va="center",
            fontsize=8.5,
            color="#1F2937",
        )
    ax.set_xlim(0, 7.6)
    ax.set_xlabel("Matches Won")
    ax.set_title("Q4: Total Matches Won by Each Team (Color = Win %)", pad=12)
    sns.despine(left=True, bottom=True)
    save_fig(fig, "q4_team_wins.png")


def plot_q5() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q5_highest_scorer_per_match.csv")
    df["Label"] = df["Date"] + " | " + df["Player"] + " (" + df["Team"] + " vs " + df["Opponent"] + ")"
    df = df.iloc[::-1]

    fig, ax = plt.subplots(figsize=(12, 13))
    colors = sns.color_palette("crest", len(df))
    y_pos = np.arange(len(df))
    ax.hlines(y=y_pos, xmin=0, xmax=df["Runs"], color="#CBD5E1", linewidth=1.8)
    ax.scatter(df["Runs"], y_pos, color=colors, s=55, zorder=3)
    for y, val in zip(y_pos, df["Runs"]):
        ax.text(val + 1.5, y, f"{int(val)}", va="center", fontsize=8, color="#1F2937")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(df["Label"], fontsize=7.8)
    ax.set_xlim(0, df["Runs"].max() * 1.12)
    ax.set_xlabel("Runs Scored")
    ax.set_title("Q5: Highest Run Scorer in Each Match (All 45 Matches)", pad=12)
    sns.despine(left=True, bottom=True)
    save_fig(fig, "q5_highest_scorer_per_match.png")


def plot_q6() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q6_chasing_vs_batting_first.csv")
    metrics = [
        ("WinPct", "Win Percentage (%)"),
        ("Avg_Team_Runs", "Average Team Runs"),
        ("Avg_Team_SR", "Average Team Strike Rate"),
        ("Avg_Fours", "Average Fours per Innings"),
    ]
    palette = {"Batting First": "#2563EB", "Chasing": "#F97316"}

    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8))
    for ax, (col, title) in zip(axes.flat, metrics):
        sns.barplot(data=df, x="Situation", y=col, hue="Situation", palette=palette, legend=False, ax=ax)
        for p in ax.patches:
            h = p.get_height()
            ax.text(
                p.get_x() + p.get_width() / 2,
                h + h * 0.02,
                f"{h:.2f}",
                ha="center",
                va="bottom",
                fontweight="bold",
                fontsize=10,
            )
        ax.set_ylim(0, df[col].max() * 1.18)
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.set_title(title)
    fig.suptitle("Q6: Team Performance — Batting First vs Chasing", fontsize=15, fontweight="bold", y=1.02)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    save_fig(fig, "q6_chasing_vs_batting_first.png")


def plot_q7() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q7_top_bowlers_wickets.csv").iloc[::-1]
    labels = df["Bowler"] + " (" + df["Team"] + ")"
    fig, ax = plt.subplots(figsize=(10.5, 7.5))
    colors = sns.color_palette("Purples_d", len(df))
    bars = ax.barh(labels, df["Wickets"], color=colors)
    for bar, val in zip(bars, df["Wickets"]):
        ax.text(val + 0.25, bar.get_y() + bar.get_height() / 2, f"{int(val)}", va="center", fontweight="bold")
    ax.set_xlim(0, df["Wickets"].max() * 1.18)
    ax.set_xlabel("Total Wickets (Parsed from Dismissal Column)")
    ax.set_title("Q7: Top Bowlers by Wickets Taken (≥ 9 Wickets Shown)", pad=18)
    fig.text(
        0.5,
        0.93,
        "Note: 10 bowlers tied at 9 wickets. Economy rate is not present in teams_clean.csv.",
        ha="center",
        fontsize=9.2,
        color="#6B7280",
        style="italic",
    )
    sns.despine(left=True, bottom=True)
    save_fig(fig, "q7_top_bowlers_wickets.png")


def plot_q8() -> None:
    top10 = pd.read_csv(OUTPUT_CSV_DIR / "q8_top10_boundary_scorers.csv")
    top10_rev = top10.iloc[::-1].copy()
    top10_rev["Runs_4s"] = top10_rev["Fours"] * 4
    top10_rev["Runs_6s"] = top10_rev["Sixes"] * 6

    # Raw player stats for Boundary% vs SR scatter plot
    raw = pd.read_csv(DATASET_PATH)
    raw["Player_clean"] = raw["Player"].apply(clean_player)
    raw["BoundaryRuns"] = raw["4s"] * 4 + raw["6s"] * 6
    agg = raw.groupby("Player_clean").agg(Runs=("R", "sum"), Balls=("B", "sum"), BR=("BoundaryRuns", "sum")).reset_index()
    agg = agg[agg["Balls"] >= 30].copy()
    agg["SR"] = agg["Runs"] / agg["Balls"] * 100
    agg["BoundaryPct"] = np.where(agg["Runs"] > 0, agg["BR"] / agg["Runs"] * 100, 0.0)
    top10_set = set(top10["Player"])
    agg["Group"] = np.where(agg["Player_clean"].isin(top10_set), "Top 10 Boundary Scorers", "Other Players (B ≥ 30)")
    corr = agg["BoundaryPct"].corr(agg["SR"])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 6))
    ax1.barh(top10_rev["Player"], top10_rev["Runs_4s"], color="#2563EB", label="Runs from 4s")
    ax1.barh(
        top10_rev["Player"],
        top10_rev["Runs_6s"],
        left=top10_rev["Runs_4s"],
        color="#DC2626",
        label="Runs from 6s",
    )
    for idx, (_, row) in enumerate(top10_rev.iterrows()):
        total = row["Runs_4s"] + row["Runs_6s"]
        ax1.text(total + 4, idx, f"{int(total)}", va="center", fontsize=9, fontweight="bold")
    ax1.set_xlim(0, top10_rev["BoundaryRuns"].max() * 1.18)
    ax1.set_xlabel("Boundary Runs (4s + 6s)")
    ax1.set_title("Top 10 Boundary Scorers (4s vs 6s Breakdown)")
    ax1.legend(loc="lower right")

    sns.regplot(data=agg, x="BoundaryPct", y="SR", scatter=False, color="#64748B", line_kws={"linestyle": "--", "linewidth": 1.6}, ax=ax2)
    sns.scatterplot(
        data=agg,
        x="BoundaryPct",
        y="SR",
        hue="Group",
        palette={"Top 10 Boundary Scorers": "#DC2626", "Other Players (B ≥ 30)": "#60A5FA"},
        s=75,
        alpha=0.88,
        ax=ax2,
    )
    ax2.set_xlabel("Boundary Runs % of Total Runs")
    ax2.set_ylabel("Strike Rate")
    ax2.set_title(f"Boundary % vs Strike Rate (r = {corr:.3f})")
    ax2.legend(title="", loc="upper left", fontsize=8.8)

    fig.suptitle("Q8: Boundary Runs and Strike Rate Comparison", fontsize=15, fontweight="bold", y=1.02)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    save_fig(fig, "q8_boundary_runs_vs_sr.png")


def plot_q9() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q9_top20_player_performance_score.csv").iloc[::-1]
    fig, ax = plt.subplots(figsize=(11, 8.5))
    colors = sns.color_palette("mako", len(df))
    bars = ax.barh(df["Player"] + " (" + df["Team"] + ")", df["PPS"], color=colors)
    for bar, val in zip(bars, df["PPS"]):
        ax.text(val + 1.0, bar.get_y() + bar.get_height() / 2, f"{val:.1f}", va="center", fontsize=8.8, fontweight="semibold")
    ax.set_xlim(0, 105)
    ax.set_xlabel("Player Performance Score (0–100)")
    ax.set_title("Q9: Top 20 Batsmen by Player Performance Score", pad=12)
    sns.despine(left=True, bottom=True)
    save_fig(fig, "q9_top20_player_performance_score.png")


def plot_q10() -> None:
    df = pd.read_csv(OUTPUT_CSV_DIR / "q10_top10_all_rounders.csv")
    df_rev = df.iloc[::-1]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 6))
    colors = sns.color_palette("rocket_r", len(df_rev))
    bars = ax1.barh(df_rev["Player"], df_rev["ImpactScore"], color=colors)
    for bar, val in zip(bars, df_rev["ImpactScore"]):
        ax1.text(val + 0.9, bar.get_y() + bar.get_height() / 2, f"{val:.1f}", va="center", fontsize=9, fontweight="bold")
    ax1.set_xlim(0, 85)
    ax1.set_xlabel("Match Impact Score (0–100)")
    ax1.set_title("Top 10 All-Rounders — Impact Score")

    df["WinRatePct"] = df["Wins"] / df["Matches"] * 100
    sc = ax2.scatter(
        df["Runs"],
        df["Wickets"],
        s=df["ImpactScore"] * 6.5,
        c=df["WinRatePct"],
        cmap="RdYlGn",
        vmin=0,
        vmax=100,
        edgecolors="#1F2937",
        linewidth=0.9,
        alpha=0.9,
    )
    label_offsets = {
        "Shivam Dube": (-18, 0.35),
        "Sam Curran": (-12, -0.45),
        "Ben Manenti": (4, 0.25),
        "Hardik Pandya": (-10, 0.30),
        "Glenn Phillips": (-8, -0.45),
    }
    for _, row in df.iterrows():
        short = row["Player"].split()[-1]
        dx, dy = label_offsets.get(row["Player"], (3, 0.22))
        ax2.text(row["Runs"] + dx, row["Wickets"] + dy, short, fontsize=8.5, color="#1F2937", fontweight="semibold")
    ax2.set_xlim(68, 190)
    ax2.set_ylim(2.4, 9.6)
    cbar = fig.colorbar(sc, ax=ax2)
    cbar.set_label("Win Rate (%)")
    ax2.set_xlabel("Total Runs")
    ax2.set_ylabel("Total Wickets")
    ax2.set_title("Runs vs Wickets (Bubble Size = Impact Score)")

    fig.suptitle("Q10: Top 10 All-Round Performers (Match Impact Score)", fontsize=15, fontweight="bold", y=1.02)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    save_fig(fig, "q10_top10_all_rounders.png")


def main() -> None:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Generating all 10 charts into: {CHARTS_DIR}\n")
    plot_q1()
    plot_q2()
    plot_q3()
    plot_q4()
    plot_q5()
    plot_q6()
    plot_q7()
    plot_q8()
    plot_q9()
    plot_q10()
    print(f"\nDone! All 10 PNG charts saved to: {CHARTS_DIR}")


if __name__ == "__main__":
    main()
