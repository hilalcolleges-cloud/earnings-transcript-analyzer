# Earnings Transcript Analyzer

A Python CLI tool that reads earnings call transcripts and uses the **Claude API** to extract structured financial data, then renders a clean markdown analyst report — fully automated in one command.

---

## What It Does

1. Reads any `.txt` earnings call transcript from `data/raw/`
2. Sends it to Claude (`claude-sonnet-4-6`) with a structured extraction prompt
3. Parses the JSON response into 8 financial data fields
4. Writes a machine-readable **JSON file** to `outputs/json/`
5. Generates a human-readable **markdown report** to `outputs/reports/`

---

## Tech Stack

| Layer | Choice |
|---|---|
| Language | Python 3.10+ |
| AI model | Claude (`claude-sonnet-4-6`) via Anthropic API |
| SDK | [`anthropic`](https://pypi.org/project/anthropic/) ≥ 0.25.0 |
| Config | `python-dotenv` — API key loaded from `.env` |
| Output | JSON + Markdown |

---

## Project Structure

```
earnings-transcript-analyzer/
│
├── data/
│   └── raw/                        # Place .txt transcripts here
│       └── acme_q3_2024.txt        # Sample transcript (ACME Corp Q3 2024)
│
├── outputs/
│   ├── json/                       # Auto-generated JSON extractions
│   └── reports/                    # Auto-generated markdown reports
│
├── examples/                       # Pre-generated sample output (committed)
│   ├── acme_q3_2024_output.json
│   └── acme_q3_2024_report.md
│
├── src/
│   ├── extract.py                  # Claude API call + JSON parsing
│   ├── prompt_templates.py         # Extraction prompt
│   ├── report_generator.py         # Markdown report builder
│   └── utils.py                    # File I/O + code-fence stripper
│
├── main.py                         # Entry point — processes all transcripts in data/raw/
├── requirements.txt
├── .env.example                    # Copy to .env and add your API key
└── .gitignore
```

---

## Setup

### 1. Clone and install dependencies

```bash
git clone https://github.com/your-username/earnings-transcript-analyzer.git
cd earnings-transcript-analyzer
pip install -r requirements.txt
```

### 2. Add your Anthropic API key

```bash
cp .env.example .env
```

Open `.env` and set your key:

```
ANTHROPIC_API_KEY=sk-ant-...
```

> Get a key at [console.anthropic.com](https://console.anthropic.com)

### 3. Add a transcript

Drop any earnings call transcript as a `.txt` file into `data/raw/`. A sample transcript (`acme_q3_2024.txt`) is included for immediate testing.

### 4. Run

```bash
python main.py
```

---

## Sample Input

`data/raw/acme_q3_2024.txt` — a synthetic ACME Corp Q3 2024 earnings call:

```
ACME Corp Q3 2024 Earnings Call Transcript
October 28, 2024

CEO JANE SMITH: Revenue came in at $2.4 billion, up 12% year over year.
Adjusted EPS was $1.85, beating consensus by $0.12...
```

---

## Sample Output

### JSON (`examples/acme_q3_2024_output.json`)

```json
{
  "company": "ACME Corp",
  "quarter": "Q3 2024",
  "sentiment": "positive",
  "guidance_changes": [
    "Full-year revenue guidance raised to $9.4\u2013$9.6 billion"
  ],
  "key_metrics": {
    "revenue": "$2.4 billion (up 12% year over year)",
    "adjusted_EPS": "$1.85 (beat consensus by $0.12)",
    "gross_margin": "42.3% (expanded 80 basis points)"
  },
  "management_outlook": "Management is optimistic, citing strong cloud growth...",
  "risks": [
    "Macroeconomic uncertainty and FX headwinds",
    "Elevated semiconductor lead times"
  ],
  "analyst_questions": [
    { "analyst": "Alex Chen (Goldman Sachs)", "topic": "Cloud pricing pressure" }
  ]
}
```

### Markdown Report (`examples/acme_q3_2024_report.md`)

```markdown
# Earnings Analysis: ACME Corp — Q3 2024

## Overall Sentiment
**POSITIVE**

## Key Metrics
- **revenue**: $2.4 billion (up 12% year over year)
- **adjusted_EPS**: $1.85 (beat consensus by $0.12)
...
```

See [`examples/`](./examples/) for the full output files.

---

## Extracted Fields

| Field | Type | Description |
|---|---|---|
| `company` | string | Company name |
| `quarter` | string | Reporting period (e.g. `Q3 2024`) |
| `sentiment` | string | `positive` / `neutral` / `negative` / `mixed` |
| `guidance_changes` | array | Forward guidance updates from management |
| `key_metrics` | object | Revenue, EPS, margins, and other headline numbers |
| `management_outlook` | string | Summary of management's business view |
| `risks` | array | Key risks and headwinds mentioned |
| `analyst_questions` | array | `{ analyst, topic }` pairs from the Q&A session |

---

## Error Handling

- Missing API key → prints a clear message and exits
- No transcripts found → prompts to add files and exits
- Per-file errors (bad file, API failure, non-JSON response) → logged and skipped; remaining files continue processing
