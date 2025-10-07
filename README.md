# NBA Team Matchup Project

This project randomly drafts two teams of NBA players and compares them using player data from the **balldontlie.io** API.  
If API stats are unavailable, teams are generated and the matchup is left open to interpretation.

---

##  How It Works
- Fetches player data from the API.
- Randomly drafts players into two teams.
- Calculates or compares basic performance metrics.
- Displays each team’s roster and matchup result.

---

## Technologies Used
- Python 3.9+
- Requests library
- dotenv (for environment variables)
- Git + GitHub for version control

---

## 🧾 Issues

| # | Issue | Solution |

| 1 | API returned 401 error when fetching stats | Added API key in `.env` and used `load_dotenv()` |
| 2 | Team drafting produced unbalanced rosters | Adjusted randomization logic to ensure position diversity |
| 3 | Git push failed due to remote conflicts | Used `git pull --allow-unrelated-histories` and committed merge |

---

## Next Steps
- Refine player draft algorithm
- Improve API data visualization
