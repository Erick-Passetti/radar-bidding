<p align="center"><img src="docs/radar.svg" alt="A radar finding tenders and scoring them" width="560"></p>

# Public Tender Radar

Brazilian public bodies publish thousands of tenders, and most of them have nothing to do with your company. This app searches the national procurement portal ([PNCP](https://pncp.gov.br)) for your keywords, saves what it finds and scores how well each tender fits you, with the reason behind every score.

![Filtering saved tenders](docs/filters.png)

<sub>Screenshots use made-up data.</sub>

## How it works

```mermaid
flowchart LR
    K[Your keywords] --> S[Playwright scraper<br/>PNCP]
    S --> D[Remove duplicates]
    D --> C[Detect category]
    C --> DB[(Database)]
    DB --> M[Match to your keywords]
    M --> UI[React app]
    DB --> F[Fit score, 0 to 100]
    F --> API[API]
```

**Duplicates** are caught three ways: same portal ID, same title and buyer, or titles more than 90% alike.

**The score is a set of weighted rules, not a trained model,** so every number can be explained:

| Factor | Weight | How it is measured |
| --- | --- | --- |
| Keywords | 40% | Share of your keywords found in the tender |
| Business activity (CNAE) | 30% | Terms linked to your CNAE code found in the tender |
| Location | 10% | Neutral for now |
| Estimated value | 10% | Neutral for now |
| Procurement type | 10% | Favors the types small companies usually bid on |

## What you can do

- Register, log in and manage your keywords
- Search PNCP and keep the results
- Filter by keyword, buyer, category, state, city, value and type
- Favorite, archive or ignore a tender
- Use it in Portuguese, English or German

![Managing keywords](docs/keywords.png)

The API also covers fit scores, notes, tasks with due dates and proposal drafts made from templates. Those have no screens yet.

## Try it

You need Python 3.11+ and Node.js 18+. This setup uses SQLite, so there is no database to install.

```bash
git clone https://github.com/Erick-Passetti/radar-bidding.git
cd radar-bidding/backend

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Create `backend/.env` with it:

```env
DB_URL=sqlite:///./radar.db
JWT_SECRET=paste-the-key-here
```

Start the API, with docs at `http://localhost:8000/docs`:

```bash
uvicorn main:app --reload
```

In another terminal, start the app at `http://localhost:3000`:

```bash
cd radar-bidding/frontend
npm install
npm start
```

To use MySQL instead, replace `DB_URL` with `DB_HOST`, `DB_USER`, `DB_PASSWORD` and `DB_NAME`.

## Stack

**Backend:** Python, FastAPI, SQLAlchemy, Playwright, JWT and bcrypt<br>
**Frontend:** React, TypeScript, Tailwind CSS<br>
**Database:** MySQL or SQLite

## Not done yet

- **More portals.** The scraper has a common interface for them, but PNCP is the only one implemented.
- **Location and value in the score.** Both count as neutral today.
- **Excel and PDF export, and reading tender PDFs.** The routes exist, but return placeholders.
- **Full translation.** A few labels still show in Portuguese in the other languages.
- **Automated tests.**

## License

See [LICENSE](LICENSE).
