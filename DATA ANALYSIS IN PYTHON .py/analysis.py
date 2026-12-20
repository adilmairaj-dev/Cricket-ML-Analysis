"""Cricket Data Analysis - All 10 Questions (Section 1: Match Results Dataset).

Reads ORIGINAL-DATASET/teams_clean.csv, cleans inconsistencies, prints formatted
answers for all 10 questions in Cricket 10 Questions.pdf, and saves CSV
summaries to `OUTPUT OF EACH-10-QUESTIONS IN EXCEL/`.

Usage:
    python "DATA ANALYSIS IN PYTHON .py/analysis.py"
"""

from pathlib import Path
import re
import numpy as np
import pandas as pd

# Resolve paths relative to this script so it works from any working directory
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
DATASET_PATH = PROJECT_ROOT / "ORIGINAL-DATASET" / "teams_clean.csv"
OUTPUT_DIR = PROJECT_ROOT / "OUTPUT OF EACH-10-QUESTIONS IN EXCEL"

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

# Normalize bowler abbreviations extracted from the Dismissal column using (bowling_team, raw_name)
BOWLER_NORM = {
    # Afghanistan
    ("Afghanistan", "Omarzai"): "Azmatullah Omarzai",
    ("Afghanistan", "M. Nabi"): "Mohammad Nabi",
    ("Afghanistan", "Mujeeb"): "Mujeeb Ur Rahman",
    ("Afghanistan", "Rashid"): "Rashid Khan",
    # Australia
    ("Australia", "Zampa"): "Adam Zampa",
    ("Australia", "Ellis"): "Nathan Ellis",
    ("Australia", "Stoinis"): "Marcus Stoinis",
    ("Australia", "Green"): "Cameron Green",
    ("Australia", "Kuhnemann"): "Matthew Kuhnemann",
    # Canada
    ("Canada", "Bin Zafar"): "Saad Bin Zafar",
    ("Canada", "Heyliger"): "Dillon Heyliger",
    ("Canada", "D. Heyliger"): "Dillon Heyliger",
    ("Canada", "Bajwa"): "Dilpreet Bajwa",
    ("Canada", "Patel"): "Ansh Patel",
    ("Canada", "Jaskarandeep"): "Jaskarandeep Singh",
    # England
    ("England", "Rashid"): "Adil Rashid",
    ("England", "Archer"): "Jofra Archer",
    ("England", "Curran"): "Sam Curran",
    ("England", "Dawson"): "Liam Dawson",
    ("England", "Jacks"): "Will Jacks",
    ("England", "Overton"): "Jamie Overton",
    # India
    ("India", "Bumrah"): "Jasprit Bumrah",
    ("India", "Varun"): "Varun Chakravarthy",
    ("India", "Chakaravarthy"): "Varun Chakravarthy",
    ("India", "Varun Chakaravarthy"): "Varun Chakravarthy",
    ("India", "Dube"): "Shivam Dube",
    ("India", "Pandya"): "Hardik Pandya",
    ("India", "Patel"): "Axar Patel",
    # Ireland
    ("Ireland", "Delany"): "Gareth Delany",
    ("Ireland", "Dockrell"): "George Dockrell",
    ("Ireland", "Humphreys"): "Matthew Humphreys",
    ("Ireland", "Little"): "Joshua Little",
    ("Ireland", "MR Adair"): "Mark Adair",
    ("Ireland", "McCarthy"): "Barry McCarthy",
    ("Ireland", "Tector"): "Harry Tector",
    # Italy
    ("Italy", "Hasan"): "Ali Hasan",
    ("Italy", "B. Manenti"): "Ben Manenti",
    ("Italy", "BAD Manenti"): "Ben Manenti",
    ("Italy", "Manenti"): "Ben Manenti",
    ("Italy", "Draca"): "Jack Draca",
    ("Italy", "Kalugamage"): "Crishan Kalugamage",
    ("Italy", "Smuts"): "JJ Smuts",
    ("Italy", "Stewart"): "Grant Stewart",
    # Namibia
    ("Namibia", "Erasmus"): "Gerhard Erasmus",
    ("Namibia", "Myburgh"): "Willem Myburgh",
    ("Namibia", "Scholtz"): "Bernard Scholtz",
    ("Namibia", "Shikongo"): "Ben Shikongo",
    ("Namibia", "Smit"): "JJ Smit",
    # Nepal
    ("Nepal", "Yadav"): "Nandan Yadav",
    # Netherlands
    ("Netherlands", "Dutt"): "Aryan Dutt",
    ("Netherlands", "Klaassen"): "Fred Klaassen",
    ("Netherlands", "Klein"): "Kyle Klein",
    ("Netherlands", "van Beek"): "Logan van Beek",
    ("Netherlands", "Meekeren"): "Paul van Meekeren",
    ("Netherlands", "van Meekeren"): "Paul van Meekeren",
    ("Netherlands", "de Leede"): "Bas de Leede",
    ("Netherlands", "v.d. Merwe"): "Roelof van der Merwe",
    # New Zealand
    ("New Zealand", "Duffy"): "Jacob Duffy",
    ("New Zealand", "Ferguson"): "Lockie Ferguson",
    ("New Zealand", "L. Ferguson"): "Lockie Ferguson",
    ("New Zealand", "G. Phillips"): "Glenn Phillips",
    ("New Zealand", "Phillips"): "Glenn Phillips",
    ("New Zealand", "Henry"): "Matt Henry",
    ("New Zealand", "Jamieson"): "Kyle Jamieson",
    ("New Zealand", "Neesham"): "James Neesham",
    ("New Zealand", "R. Ravindra"): "Rachin Ravindra",
    ("New Zealand", "Ravindra"): "Rachin Ravindra",
    ("New Zealand", "Santner"): "Mitchell Santner",
    # Oman
    ("Oman", "Ramanandi"): "Jiten Ramanandi",
    # Pakistan
    ("Pakistan", "Abrar"): "Abrar Ahmed",
    ("Pakistan", "Afridi"): "Shaheen Afridi",
    ("Pakistan", "Shaheen Shah Afridi"): "Shaheen Afridi",
    ("Pakistan", "Mirza"): "Salman Mirza",
    ("Pakistan", "Nawaz"): "Mohammad Nawaz",
    ("Pakistan", "Saim"): "Saim Ayub",
    ("Pakistan", "van Schalkwyk"): "Shadley van Schalkwyk",
    # Scotland
    ("Scotland", "Currie"): "Brad Currie",
    ("Scotland", "Davidson"): "Oliver Davidson",
    ("Scotland", "Leask"): "Michael Leask",
    ("Scotland", "McMullen"): "Brandon McMullen",
    ("Scotland", "Sharif"): "Safyaan Sharif",
    ("Scotland", "Watt"): "Mark Watt",
    ("Scotland", "Wheal"): "Brad Wheal",
    # South Africa
    ("South Africa", "Bosch"): "Corbin Bosch",
    ("South Africa", "Linde"): "George Linde",
    ("South Africa", "Jansen"): "Marco Jansen",
    ("South Africa", "Maharaj"): "Keshav Maharaj",
    ("South Africa", "Markram"): "Aiden Markram",
    ("South Africa", "Ngidi"): "Lungi Ngidi",
    ("South Africa", "Rabada"): "Kagiso Rabada",
    # Sri Lanka
    ("Sri Lanka", "Chameera"): "Dushmantha Chameera",
    ("Sri Lanka", "D. Chameera"): "Dushmantha Chameera",
    ("Sri Lanka", "Madushanka"): "Dilshan Madushanka",
    ("Sri Lanka", "Hasaranga"): "Wanindu Hasaranga",
    ("Sri Lanka", "Hemantha"): "Dushan Hemantha",
    ("Sri Lanka", "PHKD Mendis"): "Kamindu Mendis",
    ("Sri Lanka", "K. Mendis"): "Kamindu Mendis",
    ("Sri Lanka", "Pathirana"): "Matheesha Pathirana",
    ("Sri Lanka", "Shanaka"): "Dasun Shanaka",
    ("Sri Lanka", "Theekshana"): "Maheesh Theekshana",
    ("Sri Lanka", "Wellalage"): "Dunith Wellalage",
    # UAE
    ("UAE", "Arfan"): "Muhammad Arfan",
    ("UAE", "Farooq"): "Muhammad Farooq",
    ("UAE", "Jawadullah"): "Muhammad Jawadullah",
    ("UAE", "Junaid"): "Junaid Siddique",
    # USA
    ("USA", "Ranjane"): "Shubham Ranjane",
    ("USA", "Netravalkar"): "Saurabh Netravalkar",
    ("USA", "Kenjige"): "Nosthush Kenjige",
    ("USA", "van Schalkwyk"): "Shadley van Schalkwyk",
    # West Indies
    ("West Indies", "Chase"): "Roston Chase",
    ("West Indies", "Forde"): "Matthew Forde",
    ("West Indies", "Holder"): "Jason Holder",
    ("West Indies", "Hosein"): "Akeal Hosein",
    ("West Indies", "Joseph"): "Shamar Joseph",
    ("West Indies", "Motie"): "Gudakesh Motie",
    ("West Indies", "Shepherd"): "Romario Shepherd",
    # Zimbabwe
    ("Zimbabwe", "Burl"): "Ryan Burl",
    ("Zimbabwe", "Cremer"): "Graeme Cremer",
    ("Zimbabwe", "Evans"): "Brad Evans",
    ("Zimbabwe", "Maposa"): "Tinotenda Maposa",
    ("Zimbabwe", "Masakadza"): "Wellington Masakadza",
    ("Zimbabwe", "Muzarabani"): "Blessing Muzarabani",
    ("Zimbabwe", "Ngarava"): "Richard Ngarava",
}


def clean_team(name: str) -> str:
    cleaned = str(name).strip()
    return TEAM_FIXES.get(cleaned, cleaned)


def fix_name_corruption(text: str) -> str:
    result = str(text)
    for bad, good in NAME_CORRUPTION_FIXES.items():
        result = result.replace(bad, good)
    return result


def clean_player(name: str) -> str:
    cleaned = fix_name_corruption(name).replace("(c)", "").replace("†", "").strip()
    return re.sub(r"\s+", " ", cleaned)


def extract_bowler_raw(dismissal: str) -> str | None:
    text = str(dismissal).strip()
    lower = text.lower()
    if lower in ("not out", "retired hurt", "retired out", "absent hurt", "dnb"):
        return None
    if any(k in lower for k in ("run out", "obstructing", "timed out", "hit the ball twice")):
        return None
    match = re.search(r"\bb\s+(.+)$", text)
    return fix_name_corruption(match.group(1).strip()) if match else None


def minmax(series: pd.Series) -> pd.Series:
    span = series.max() - series.min()
    if span == 0:
        return pd.Series(0.0, index=series.index)
    return (series - series.min()) / span


def section_header(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def load_and_clean(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Team_clean"] = df["Team"].apply(clean_team)
    df["Vs_clean"] = df["Vs"].apply(clean_team)
    df["Player_clean"] = df["Player"].apply(clean_player)
    df["Match_ID"] = df.apply(
        lambda r: f"{r['Date']}_{' vs '.join(sorted([r['Team_clean'], r['Vs_clean']]))}",
        axis=1,
    )
    df["Date_dt"] = pd.to_datetime(df["Date"], format="%d.%m.%y")
    df["BoundaryRuns"] = df["4s"] * 4 + df["6s"] * 6
    df["Bowler_raw"] = df["Dismissal"].apply(extract_bowler_raw)
    df["Bowler_norm"] = df.apply(
        lambda r: BOWLER_NORM.get((r["Vs_clean"], r["Bowler_raw"]), r["Bowler_raw"])
        if pd.notna(r["Bowler_raw"])
        else None,
        axis=1,
    )
    return df


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = load_and_clean(DATASET_PATH)

    print("CRICKET DATA ANALYSIS REPORT")
    print(f"Dataset : {DATASET_PATH}")
    print(
        f"Summary : {len(df)} batting rows | {df['Match_ID'].nunique()} matches | "
        f"{df['Team_clean'].nunique()} teams | {df['Player_clean'].nunique()} players"
    )
    print("Note    : Data contains no economy-rate/overs columns (Q7 & Q10).")
    print("Note    : 15.02.26 India vs Pakistan rows duplicate 7.2.26 India vs USA.")

    # Pre-aggregate player batting stats
    batting = (
        df.groupby("Player_clean")
        .agg(
            Team=("Team_clean", lambda s: s.mode().iloc[0]),
            Matches=("Match_ID", "nunique"),
            Runs=("R", "sum"),
            Balls=("B", "sum"),
            Fours=("4s", "sum"),
            Sixes=("6s", "sum"),
            BoundaryRuns=("BoundaryRuns", "sum"),
            Wins=("Win", "sum"),
        )
        .reset_index()
        .rename(columns={"Player_clean": "Player"})
    )
    batting["SR"] = np.where(batting["Balls"] > 0, batting["Runs"] / batting["Balls"] * 100, 0.0)
    batting["BoundaryPct"] = np.where(
        batting["Runs"] > 0, batting["BoundaryRuns"] / batting["Runs"] * 100, 0.0
    )

    # ------------------------------------------------------------------ Q1
    section_header("Q1. TOP 10 BATSMEN BY TOTAL RUNS SCORED")
    q1 = (
        batting.sort_values(["Runs", "SR"], ascending=[False, False])
        .head(10)[["Player", "Team", "Matches", "Runs", "Balls", "Fours", "Sixes", "SR"]]
        .reset_index(drop=True)
    )
    q1["SR"] = q1["SR"].round(2)
    q1.index += 1
    print(q1.to_string())
    q1.to_csv(OUTPUT_DIR / "q1_top10_runs.csv", index_label="Rank")

    # ------------------------------------------------------------------ Q2
    section_header("Q2. TOP 10 PLAYERS BY STRIKE RATE (MIN 50 BALLS FACED)")
    q2 = (
        batting[batting["Balls"] >= 50]
        .sort_values("SR", ascending=False)
        .head(10)[["Player", "Team", "Matches", "Runs", "Balls", "Fours", "Sixes", "SR"]]
        .reset_index(drop=True)
    )
    q2["SR"] = q2["SR"].round(2)
    q2.index += 1
    print(q2.to_string())
    q2.to_csv(OUTPUT_DIR / "q2_top10_strike_rate.csv", index_label="Rank")

    # ------------------------------------------------------------------ Q3
    section_header("Q3. PLAYER WITH MOST FOURS AND MOST SIXES")
    top_fours = batting.sort_values("Fours", ascending=False).head(5)[
        ["Player", "Team", "Fours", "Runs", "Matches"]
    ]
    top_sixes = batting.sort_values("Sixes", ascending=False).head(5)[
        ["Player", "Team", "Sixes", "Runs", "Matches"]
    ]
    print(
        f"Most Fours: {top_fours.iloc[0]['Player']} ({top_fours.iloc[0]['Team']}) "
        f"- {int(top_fours.iloc[0]['Fours'])} fours"
    )
    print(top_fours.to_string(index=False))
    print(
        f"\nMost Sixes: {top_sixes.iloc[0]['Player']} ({top_sixes.iloc[0]['Team']}) "
        f"- {int(top_sixes.iloc[0]['Sixes'])} sixes"
    )
    print(top_sixes.to_string(index=False))
    top_fours.to_csv(OUTPUT_DIR / "q3_top_fours.csv", index=False)
    top_sixes.to_csv(OUTPUT_DIR / "q3_top_sixes.csv", index=False)

    # ------------------------------------------------------------------ Q4
    section_header("Q4. TEAM WITH HIGHEST NUMBER OF MATCHES WON")
    team_matches = df[["Match_ID", "Team_clean", "Win", "Chase"]].drop_duplicates()
    q4 = (
        team_matches.groupby("Team_clean")
        .agg(Matches=("Match_ID", "nunique"), Wins=("Win", "sum"))
        .reset_index()
        .rename(columns={"Team_clean": "Team"})
    )
    q4["Losses"] = q4["Matches"] - q4["Wins"]
    q4["WinPct"] = (q4["Wins"] / q4["Matches"] * 100).round(1)
    q4 = q4.sort_values(["Wins", "WinPct"], ascending=[False, False]).reset_index(drop=True)
    q4.index += 1
    print(
        f"Top Team: {q4.iloc[0]['Team']} - {int(q4.iloc[0]['Wins'])} wins "
        f"in {int(q4.iloc[0]['Matches'])} matches ({q4.iloc[0]['WinPct']}%)\n"
    )
    print(q4.to_string())
    q4.to_csv(OUTPUT_DIR / "q4_team_wins.csv", index_label="Rank")

    # ------------------------------------------------------------------ Q5
    section_header("Q5. HIGHEST RUN SCORER IN EACH MATCH (ALL 45 MATCHES)")
    max_runs = df.groupby("Match_ID")["R"].transform("max")
    q5 = (
        df[df["R"] == max_runs]
        .sort_values(["Date_dt", "Match_ID"], ascending=[True, True])[
            ["Date", "Player_clean", "Team_clean", "Vs_clean", "R", "B"]
        ]
        .rename(
            columns={
                "Player_clean": "Player",
                "Team_clean": "Team",
                "Vs_clean": "Opponent",
                "R": "Runs",
                "B": "Balls",
            }
        )
        .reset_index(drop=True)
    )
    q5.index += 1
    print(q5.to_string())
    q5.to_csv(OUTPUT_DIR / "q5_highest_scorer_per_match.csv", index_label="MatchNo")

    # ------------------------------------------------------------------ Q6
    section_header("Q6. CHASING VS BATTING FIRST COMPARISON")
    innings = (
        df.groupby(["Match_ID", "Team_clean", "Chase", "Win"])
        .agg(
            Team_Runs=("R", "sum"),
            Balls_Faced=("B", "sum"),
            Fours=("4s", "sum"),
            Sixes=("6s", "sum"),
        )
        .reset_index()
    )
    innings["Team_SR"] = innings["Team_Runs"] / innings["Balls_Faced"] * 100
    q6 = (
        innings.groupby("Chase")
        .agg(
            Innings=("Match_ID", "count"),
            Wins=("Win", "sum"),
            Avg_Team_Runs=("Team_Runs", "mean"),
            Median_Runs=("Team_Runs", "median"),
            Avg_Team_SR=("Team_SR", "mean"),
            Avg_Fours=("Fours", "mean"),
            Avg_Sixes=("Sixes", "mean"),
        )
        .reset_index()
    )
    q6["Situation"] = q6["Chase"].map({0: "Batting First", 1: "Chasing"})
    q6["WinPct"] = (q6["Wins"] / q6["Innings"] * 100).round(2)
    q6 = q6[
        [
            "Situation",
            "Innings",
            "Wins",
            "WinPct",
            "Avg_Team_Runs",
            "Median_Runs",
            "Avg_Team_SR",
            "Avg_Fours",
            "Avg_Sixes",
        ]
    ].round(2)
    print(q6.to_string(index=False))
    print(
        "\nInsight: Chasing wins slightly more often (51.11% vs 48.89%), while "
        "batting first averages +19.45 more runs (166.16 vs 146.71)."
    )
    q6.to_csv(OUTPUT_DIR / "q6_chasing_vs_batting_first.csv", index=False)

    # ------------------------------------------------------------------ Q7
    section_header("Q7. TOP 10 BOWLERS BY WICKETS (PARSED FROM DISMISSAL COLUMN)")
    print("Note: Economy rate / overs bowled are NOT present in teams_clean.csv.\n")
    bowler_stats = (
        df.dropna(subset=["Bowler_norm"])
        .groupby("Bowler_norm")
        .agg(
            Team=("Vs_clean", lambda s: s.mode().iloc[0]),
            Wickets=("Bowler_norm", "count"),
            Matches_With_Wkt=("Match_ID", "nunique"),
        )
        .reset_index()
        .rename(columns={"Bowler_norm": "Bowler"})
        .sort_values(["Wickets", "Matches_With_Wkt", "Bowler"], ascending=[False, True, True])
        .reset_index(drop=True)
    )
    bowler_stats["Avg_Economy"] = "Not in dataset"
    q7 = bowler_stats[bowler_stats["Wickets"] >= 9].copy()
    q7.index += 1
    print("Showing all bowlers with >= 9 wickets (10-way tie for 8th place):")
    print(q7.to_string())
    q7.to_csv(OUTPUT_DIR / "q7_top_bowlers_wickets.csv", index_label="Rank")

    # ------------------------------------------------------------------ Q8
    section_header("Q8. MOST RUNS THROUGH BOUNDARIES (4s & 6s) VS STRIKE RATE")
    q8 = (
        batting.sort_values("BoundaryRuns", ascending=False)
        .head(10)[["Player", "Team", "Runs", "Fours", "Sixes", "BoundaryRuns", "BoundaryPct", "SR"]]
        .reset_index(drop=True)
    )
    q8[["BoundaryPct", "SR"]] = q8[["BoundaryPct", "SR"]].round(2)
    q8.index += 1
    print(q8.to_string())

    top10_set = set(q8["Player"])
    top10_raw = batting[batting["Player"].isin(top10_set)]
    others_all = batting[(~batting["Player"].isin(top10_set)) & (batting["Balls"] > 0)]
    others_50 = batting[(~batting["Player"].isin(top10_set)) & (batting["Balls"] >= 50)]
    corr_b30 = batting[batting["Balls"] >= 30]["BoundaryPct"].corr(
        batting[batting["Balls"] >= 30]["SR"]
    )
    print("\nStrike Rate Comparison:")
    print(
        f"  Top 10 Boundary Scorers : Weighted SR = "
        f"{top10_raw['Runs'].sum() / top10_raw['Balls'].sum() * 100:.2f} | "
        f"Mean SR = {top10_raw['SR'].mean():.2f}"
    )
    print(
        f"  Others (B >= 50, n={len(others_50)}) : Weighted SR = "
        f"{others_50['Runs'].sum() / others_50['Balls'].sum() * 100:.2f} | "
        f"Mean SR = {others_50['SR'].mean():.2f}"
    )
    print(
        f"  All Others (B > 0, n={len(others_all)}): Weighted SR = "
        f"{others_all['Runs'].sum() / others_all['Balls'].sum() * 100:.2f} | "
        f"Mean SR = {others_all['SR'].mean():.2f}"
    )
    print(f"  Correlation (Boundary% vs SR, B >= 30): r = {corr_b30:.3f}")
    q8.to_csv(OUTPUT_DIR / "q8_top10_boundary_scorers.csv", index_label="Rank")

    # ------------------------------------------------------------------ Q9
    section_header("Q9. PLAYER PERFORMANCE SCORE - TOP 20 BATSMEN")
    print(
        "Formula (min-max normalized, min 20 balls faced, 0-100 scale):\n"
        "  PPS = 100 * (0.35*Runs + 0.25*SR + 0.15*4s + 0.15*6s + 0.10*Balls)\n"
    )
    b_q9 = batting[batting["Balls"] >= 20].copy()
    b_q9["PPS"] = (
        0.35 * minmax(b_q9["Runs"])
        + 0.25 * minmax(b_q9["SR"])
        + 0.15 * minmax(b_q9["Fours"])
        + 0.15 * minmax(b_q9["Sixes"])
        + 0.10 * minmax(b_q9["Balls"])
    ) * 100
    q9 = (
        b_q9.sort_values("PPS", ascending=False)
        .head(20)[["Player", "Team", "Runs", "Balls", "SR", "Fours", "Sixes", "PPS"]]
        .round(2)
        .reset_index(drop=True)
    )
    q9.index += 1
    print(q9.to_string())
    q9.to_csv(OUTPUT_DIR / "q9_top20_player_performance_score.csv", index_label="Rank")

    # ------------------------------------------------------------------ Q10
    section_header("Q10. TOP 10 ALL-ROUND PERFORMERS (MATCH IMPACT SCORE)")
    print(
        "Filter : >= 20 runs AND >= 2 wickets (economy rate unavailable in dataset)\n"
        "Formula (min-max normalized, 0-100 scale):\n"
        "  Impact = 100 * (0.30*Wickets + 0.25*Runs + 0.15*SR + 0.15*BoundaryRuns + 0.15*WinRate)\n"
    )
    all_round = pd.merge(
        batting[["Player", "Team", "Matches", "Runs", "SR", "BoundaryRuns", "Wins"]],
        bowler_stats[["Bowler", "Wickets"]].rename(columns={"Bowler": "Player"}),
        on="Player",
        how="inner",
    )
    ar = all_round[(all_round["Runs"] >= 20) & (all_round["Wickets"] >= 2)].copy()
    ar["WinRate"] = np.where(ar["Matches"] > 0, ar["Wins"] / ar["Matches"], 0.0)
    ar["ImpactScore"] = (
        0.30 * minmax(ar["Wickets"])
        + 0.25 * minmax(ar["Runs"])
        + 0.15 * minmax(ar["SR"])
        + 0.15 * minmax(ar["BoundaryRuns"])
        + 0.15 * minmax(ar["WinRate"])
    ) * 100
    q10 = (
        ar.sort_values("ImpactScore", ascending=False)
        .head(10)[["Player", "Team", "Runs", "Wickets", "SR", "BoundaryRuns", "Wins", "Matches", "ImpactScore"]]
        .round(2)
        .reset_index(drop=True)
    )
    q10.index += 1
    print(q10.to_string())
    q10.to_csv(OUTPUT_DIR / "q10_top10_all_rounders.csv", index_label="Rank")

    # ------------------------------------------------------------------ Dedup note
    section_header("DEDUPLICATION SENSITIVITY NOTE (15.02.26 IND vs PAK)")
    df_dedup = df[~((df["Date"] == "15.02.26") & (df["Team_clean"].isin(["India", "Pakistan"])))]
    print("Excluding the duplicated 15.02.26 India vs Pakistan match:")
    print(
        f"  - Suryakumar Yadav runs : {int(batting.loc[batting['Player']=='Suryakumar Yadav', 'Runs'].iloc[0])} "
        f"-> {int(df_dedup[df_dedup['Player_clean']=='Suryakumar Yadav']['R'].sum())}"
    )
    ind_wins_dedup = int(
        df_dedup[["Match_ID", "Team_clean", "Win"]]
        .drop_duplicates()
        .query("Team_clean == 'India'")["Win"]
        .sum()
    )
    print(f"  - India wins            : 5 -> {ind_wins_dedup} (South Africa remains #1 with 6)")
    van_wkt_dedup = int((df_dedup["Bowler_norm"] == "Shadley van Schalkwyk").sum())
    print(f"  - van Schalkwyk wickets : 17 -> {van_wkt_dedup} (still #1)")

    print(f"\nAll 10 question CSV summaries saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
