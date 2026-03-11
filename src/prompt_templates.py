EXTRACTION_PROMPT = """Analyze the following earnings call transcript and extract structured information.

Return a JSON object with exactly these fields:
- company: string (company name)
- quarter: string (e.g. "Q3 2024")
- sentiment: string (one of: "positive", "neutral", "negative", "mixed")
- guidance_changes: array of strings describing any forward guidance updates
- key_metrics: object with metric names as keys and string values (e.g. revenue, EPS, gross margin)
- management_outlook: string summarizing management's overall view on the business
- risks: array of strings listing key risks mentioned
- analyst_questions: array of objects, each with "analyst" (string) and "topic" (string) fields

Transcript:
{transcript}

Return only valid JSON with no additional text, markdown, or code fences."""
