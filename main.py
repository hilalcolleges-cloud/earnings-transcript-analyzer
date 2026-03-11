import os
import sys

from dotenv import load_dotenv

from src.extract import extract_transcript
from src.report_generator import generate_report
from src.utils import find_transcripts, load_transcript, save_json

TRANSCRIPTS_DIR = "data/raw"
JSON_OUT_DIR = "outputs/json"
REPORTS_OUT_DIR = "outputs/reports"


def main() -> None:
    load_dotenv()

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY is not set. Add it to your .env file.")
        sys.exit(1)

    transcripts = find_transcripts(TRANSCRIPTS_DIR)
    if not transcripts:
        print(f"No .txt transcripts found in {TRANSCRIPTS_DIR}/")
        print("Add an earnings transcript (.txt) to that folder and re-run.")
        sys.exit(1)

    for transcript_path in transcripts:
        stem = os.path.splitext(os.path.basename(transcript_path))[0]
        print(f"\nProcessing: {transcript_path}")

        try:
            transcript_text = load_transcript(transcript_path)
        except OSError as e:
            print(f"  [ERROR] Could not read file: {e}")
            continue

        try:
            print("  Sending to Claude API...")
            extracted = extract_transcript(transcript_text, api_key)
        except ValueError as e:
            print(f"  [ERROR] Extraction failed: {e}")
            continue
        except Exception as e:
            print(f"  [ERROR] API error: {e}")
            continue

        json_path = os.path.join(JSON_OUT_DIR, f"{stem}.json")
        save_json(extracted, json_path)
        print(f"  JSON saved  → {json_path}")

        report_path = os.path.join(REPORTS_OUT_DIR, f"{stem}.md")
        generate_report(extracted, report_path)
        print(f"  Report saved → {report_path}")

    print("\nDone.")


if __name__ == "__main__":
    main()
