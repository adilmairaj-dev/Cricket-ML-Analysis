# Cricket Data Analysis (10 Questions)

Data analysis of [`ORIGINAL-DATASET/teams_clean.csv`](ORIGINAL-DATASET/teams_clean.csv) answering all 10 questions from [`ORIGINAL-QUESTIONS/Cricket 10 Questions.pdf`](ORIGINAL-QUESTIONS/Cricket%2010%20Questions.pdf) (Section 1: Match Results Dataset).

## Folder Structure

```text
Cricket-ML-Analysis/
├── DATA ANALYSIS IN PYTHON .py/
│   └── analysis.py                        # Complete Python analysis for all 10 questions
├── ORIGINAL-DATASET/
│   └── teams_clean.csv                    # Raw batting scorecard dataset
├── ORIGINAL-QUESTIONS/
│   └── Cricket 10 Questions.pdf           # Assignment questions (Section 1)
├── OUTPUT OF EACH-10-QUESTIONS IN EXCEL/
│   ├── q1_top10_runs.csv
│   ├── q2_top10_strike_rate.csv
│   ├── q3_top_fours.csv
│   ├── q3_top_sixes.csv
│   ├── q4_team_wins.csv
│   ├── q5_highest_scorer_per_match.csv
│   ├── q6_chasing_vs_batting_first.csv
│   ├── q7_top_bowlers_wickets.csv
│   ├── q8_top10_boundary_scorers.csv
│   ├── q9_top20_player_performance_score.csv
│   └── q10_top10_all_rounders.csv
├── visualization/
│   ├── generate_charts.py                 # Generates Matplotlib/Seaborn charts for Q1–Q10
│   ├── q1_top10_runs.png
│   ├── q2_top10_strike_rate.png
│   ├── q3_top_fours_and_sixes.png
│   ├── q4_team_wins.png
│   ├── q5_highest_scorer_per_match.png
│   ├── q6_chasing_vs_batting_first.png
│   ├── q7_top_bowlers_wickets.png
│   ├── q8_boundary_runs_vs_sr.png
│   ├── q9_top20_player_performance_score.png
│   └── q10_top10_all_rounders.png
└── README.md                              # Summary report & usage instructions
```

## How to Run

Requires Python 3 with `pandas`, `numpy`, `matplotlib`, and `seaborn`:

```bash
# 1. Run the data analysis (prints Q1–Q10 and exports CSVs)
python "DATA ANALYSIS IN PYTHON .py/analysis.py"

# 2. Generate all 10 charts (saves PNGs to visualization/)
python visualization/generate_charts.py
```

Running the script prints all 10 question outputs directly to the terminal and writes individual CSV summary files into `OUTPUT OF EACH-10-QUESTIONS IN EXCEL/`.

## Dataset Overview & Data Quality Notes

- **Size:** 745 batting rows, 45 matches, 90 team innings, 20 teams (Feb 7–28, 2026).
- **Missing bowling/economy columns:** `teams_clean.csv` only contains batting scorecards (`Date, Team, Vs, Player, Dismissal, R, B, M, 4s, 6s, SR, Chase, Win, BoundaryRate, RunMint`). It has no overs bowled, runs conceded, or economy rate columns. Wickets for **Q7** and **Q10** were extracted by parsing `b <Bowler>` from `Dismissal` (566 wickets total), and economy rate is noted as unavailable.
- **Team & name cleaning:** Normalized trailing spaces and typos in `Vs` (`Afganistan`, `Netherland`, `Zimbawe`), stripped `(c)` / `†` symbols from player names, and fixed 6 find-and-replace artifacts (`KamIndiau` → `Kamindu`, `LorCanada` → `Lorcan`, `JatIndiaer` → `Jatinder`, `RavIndiara` → `Ravindra`, `LIndiae` → `Linde`, `MilIndia` → `Milind`).
- **Non-numeric values:** 7 rows have `B = 0` (`SR = '-'` on 6 rows, `BoundaryRate = '#DIV/0!'` on 7 rows). Overall strike rates are recalculated as `(Total Runs / Total Balls) × 100`.
- **Duplicated match inside the CSV:** The `15.02.26` **India vs Pakistan** match contains exact duplicate rows from the `7.2.26` **India vs USA** match (Pakistan's batting rows even list USA players such as `Andries Gous`, `Milind Kumar`, and `Sanjay Krishnamurthi`). All tables report exact CSV numbers (matching Excel PivotTables), with deduplicated notes where rankings shift.

## Summary of Key Answers

| # | Question | Key Answer |
|---:|---|---|
| **Q1** | Top run scorer | **Sahibzada Farhan** (Pakistan) — **383 runs** (235 balls, SR 162.98) |
| **Q2** | Highest strike rate (≥ 50 balls) | **Dasun Shanaka** (Sri Lanka) — **SR 210.94** (135 runs off 64 balls) |
| **Q3** | Most 4s & most 6s | **Sahibzada Farhan** — **37 fours** and **18 sixes** |
| **Q4** | Most matches won | **South Africa** — **6 wins** in 6 matches (100%) |
| **Q5** | Highest scorer per match | Full 45-match table printed by `analysis.py` and saved to `q5_highest_scorer_per_match.csv` |
| **Q6** | Chasing vs batting first | **Chasing wins slightly more** (51.11% vs 48.89%), while **batting first averages more runs** (166.16 vs 146.71) |
| **Q7** | Top bowler by wickets | **Shadley van Schalkwyk** (USA) — **17 wickets** *(13 deduped)*; economy rate not in dataset |
| **Q8** | Top boundary scorer & SR comparison | **Sahibzada Farhan** — **256 boundary runs**; top 10 boundary scorers strike at **162.07** vs **140.52** for other players with ≥ 50 balls |
| **Q9** | Player Performance Score (Top 20) | #1 **Sahibzada Farhan** (92.15), #2 **Aiden Markram** (70.03), #3 **Suryakumar Yadav** (68.38) |
| **Q10** | All-Rounders Match Impact Score (Top 10) | #1 **Jason Holder** (72.01), #2 **Rachin Ravindra** (69.72), #3 **Hardik Pandya** (63.02) |

## Composite Score Formulas

- **Q9 — Player Performance Score (0–100, min 20 balls, min-max normalized):**
  `PPS = 100 × (0.35 × Runs + 0.25 × SR + 0.15 × 4s + 0.15 × 6s + 0.10 × Balls)`
- **Q10 — Match Impact Score (0–100, min 20 runs & 2 wickets, min-max normalized, economy rate unavailable):**
  `Impact = 100 × (0.30 × Wickets + 0.25 × Runs + 0.15 × SR + 0.15 × BoundaryRuns + 0.15 × WinRate)`
