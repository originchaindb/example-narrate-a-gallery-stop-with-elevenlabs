# Narrate a gallery stop with ElevenLabs

**Audio tourism** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3801) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#narrate-a-gallery-stop-with-elevenlabs)

**Which words should visitors hear first?** A gallery can turn approved exhibit notes into an audio guide. Storing the order with the text makes it easy to update a stop before recording.

Imagine numbered cards beside a microphone. A guide picks up only the signed cards, reads them in order and leaves the draft on the desk.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-narrate-a-gallery-stop-with-elevenlabs.git
cd example-narrate-a-gallery-stop-with-elevenlabs
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | position | body | approved |
| --- | --- | --- | --- |
| Fossil | 2 | Find the spiral | 1 |
| Shell | 1 | Look at the ridges | 1 |
| Draft | 3 | Future work | 0 |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.gallery` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT id, position, approved
FROM unishop.gallery
ORDER BY position;
```

Check the position numbers and approval flags. Shell comes before Fossil and the last card is still waiting.

### 2. Answer the question

```sql
SELECT id, body
FROM unishop.gallery
WHERE approved = 1
ORDER BY position;
```

Fetch approved lines in order. The project turns these lines into a script you can preview before choosing to send it to Eleven Labs.

```json
[
  {
    "id": "Shell",
    "body": "Look at the ridges"
  },
  {
    "id": "Fossil",
    "body": "Find the spiral"
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

[ElevenLabs text to speech](https://elevenlabs.io/docs/api-reference/text-to-speech/convert/) is optional. With the sandbox loaded, `python explore.py` reads the selected OriginChainDB rows and previews the spoken script. Review it before continuing. The optional `python explore.py --speak` sends that script to ElevenLabs, uses account credits and saves `preview.mp3` locally. Set `ELEVENLABS_API_KEY` and an authorised `ELEVENLABS_VOICE_ID` privately in your shell if you choose that step. Use only approved, fictional data. There is no broadcast or message delivery.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

Swap the two position numbers. The guide should now begin at the fossil, without rewriting either sentence.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
