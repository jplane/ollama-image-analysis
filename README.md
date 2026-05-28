# Image Classification with Ollama Cloud

Two small example scripts that send an image to a vision-capable model on the [Ollama Cloud API](https://docs.ollama.com/cloud#cloud-api-access) and print the response.

Both use the `qwen3-vl:235b-instruct` model hosted by Ollama Cloud, so no local GPU is required.

## 1. Create a free Ollama account and API key

1. Go to [ollama.com/signup](https://ollama.com/signup) and create an account (free tier is sufficient for these examples).

2. Sign in, then open [ollama.com/settings/keys](https://ollama.com/settings/keys).

3. Click **Create new key**, give it a name, and copy the generated key. You will not be able to view it again.

The free tier includes a limited hourly/daily request quota against the cloud-hosted models — see [Ollama Cloud docs](https://docs.ollama.com/cloud) for current limits.

## 2. Configure the repo

Clone the repo, then copy the env template and paste your key in:

```bash
cp .env.template .env
# edit .env and set:
# ollama_api_key='<your key from step 1>'
```

## 3. Install dependencies

Using a virtual environment is recommended:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 4. Run the examples

Make sure `comic.jpeg` (included in the repo) is in your working directory, then:

```bash
# Free-form narrative description (streamed)
python narrative_results.py

# Structured JSON output constrained by schema
python structured_results.py
```

`narrative_results.py` will stream a free-form description of the scene depicted in the comic strip. `structured_results.py` will print a JSON object like `{"panel_count": 6}`.

## 5. Try your own images

Edit either script and change the `images` list to point at a different file, plus update the `prompt` (and `format_schema` for the structured script) to suit. The `images` field accepts local file paths; the `ollama` client base64-encodes them before sending.

## Troubleshooting

- **`401 Unauthorized`** — the key in `.env` is missing, blank, or revoked. Re-check [ollama.com/settings/keys](https://ollama.com/settings/keys).

- **`model not found`** — the cloud catalog occasionally changes; list available models with `curl https://ollama.com/api/tags -H "Authorization: Bearer $ollama_api_key"` and update `ollama_model` in the script.

- **Empty output from `structured_results.py`** — the model sometimes needs a slightly more explicit prompt to satisfy the schema; try rewording.
