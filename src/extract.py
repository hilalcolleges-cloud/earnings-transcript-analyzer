import json

import anthropic

from .prompt_templates import EXTRACTION_PROMPT
from .utils import strip_code_fences


def extract_transcript(transcript_text: str, api_key: str) -> dict:
    """
    Send a transcript to Claude and return structured extraction as a dict.
    Raises ValueError if the response cannot be parsed as JSON.
    """
    client = anthropic.Anthropic(api_key=api_key)

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=(
            "You are a financial analyst assistant. "
            "Extract structured data from earnings call transcripts and return valid JSON only."
        ),
        messages=[
            {
                "role": "user",
                "content": EXTRACTION_PROMPT.format(transcript=transcript_text),
            }
        ],
    )

    raw = message.content[0].text
    cleaned = strip_code_fences(raw)

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        raise ValueError(f"Claude returned non-JSON response: {e}\n\nRaw output:\n{raw}") from e
