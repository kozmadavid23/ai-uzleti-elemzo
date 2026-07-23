# 🤖 AI Üzleti Elemző Asszisztens (AI Business Insights Assistant)

Egy kis, de teljes AI-automatizációs demó projekt, amit egy AI automatizációs
ügynökségi gyakornoki pozícióra jelentkezve készítettem. A cél az volt, hogy
bemutassam, hogyan lehet egy nyers üzleti adathalmazt (CSV) pandas-szal
feldolgozni, majd egy nagynyelvi modell (Google Gemini) segítségével emberi
nyelvű, üzleti szintű riportot generálni belőle.

A small but complete AI-automation demo project, built while applying for an
AI automation agency internship. The goal was to show how a raw business
dataset (CSV) can be processed with pandas, and then turned into a
human-readable, business-level report using a large language model (Google
Gemini).

## Miért ez a projekt? / Why this project?

A meghirdetett pozíció ezeket a területeket érinti - ezt a projektet úgy
építettem fel, hogy mindegyiket érintse egy kis léptékben:

The job posting covers these areas - this project was built to touch each of
them at a small scale:

| Feladat a hirdetésben / Task in the posting | Hol jelenik meg itt / Where it shows up here |
|---|---|
| AI eszközök kutatása / AI tool research | Google Gemini API kiválasztása és tesztelése (`ai_client.py`) |
| Prompt fejlesztés / Prompt engineering | `prompt_lab.py` - 3 promptváltozat összehasonlítása |
| AI integráció / AI integration | `ai_client.py` - API kapcsolat felépítése |
| Adatelemzés / Data analysis | `analysis.py` - pandas alapú feldolgozás |
| Dokumentáció / Documentation | ez a README, kétnyelvű kommentek a kódban |

## Mit csinál a program? / What does it do?

1. Beolvas egy értékesítési CSV-t (`data/sample_sales.csv`)
2. Kiszámolja a bevételt termékenként, régiónként és hónaponként (pandas)
3. Egy jól megtervezett prompttal elküldi ezt az adatot a Gemini modellnek
4. A modell egy strukturált, üzleti riportot ír (Executive Summary, Key
   Findings, Risks, Next Steps)
5. A riportot elmenti egy `.md` fájlba a `reports/` mappába

## Gyors indulás / Quick start

### 1. Ingyenes API kulcs szerzése (nem kell bankkártya!)
### 1. Get a free API key (no credit card needed!)

1. Menj a [Google AI Studio](https://aistudio.google.com/app/apikey) oldalra
2. Jelentkezz be a Google fiókoddal
3. Kattints: "Create API key"
4. Másold ki a kulcsot

> A Gemini API ingyenes tier-je nem igényel bankkártya-adatot, csak Google
> fiókot. Napi/perc korlátok vannak (pl. 10 kérés/perc), ami egy demó
> projekthez bőven elég.
>
> The Gemini API's free tier does not require any credit card, just a
> Google account. There are daily/per-minute limits (e.g. 10 requests/min),
> which is plenty for a demo project.

### 2. Projekt letöltése és beállítása / Setup

```bash
git clone <a-te-github-repod-URL-je>
cd ai-uzleti-elemzo

python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
# nyisd meg a .env fájlt, és illeszd be a saját API kulcsod
```

### 3. Futtatás / Run it

```bash
python main.py
python prompt_lab.py
```

A riportok a `reports/` mappában jönnek létre.
Reports are created in the `reports/` folder.

## Projekt felépítése / Project structure

```
ai-uzleti-elemzo/
├── data/
│   └── sample_sales.csv       # minta üzleti adat / sample business data
├── reports/                   # ide kerülnek a generált riportok / generated reports
├── analysis.py                # pandas alapú adatelemzés / pandas-based analysis
├── ai_client.py                # Gemini API wrapper
├── main.py                    # fő program: elemzés + AI riport / main script
├── prompt_lab.py               # prompt engineering demó / prompt engineering demo
├── requirements.txt
├── .env.example
└── README.md
```

## Biztonsági megjegyzés / Security note

Az API kulcs **soha** nem kerül a kódba vagy a Git repóba - egy `.env` fájlban
van, amit a `.gitignore` kizár a verziókezelésből. Mindig ellenőrizd feltöltés
előtt, hogy a `.env` fájl valóban nincs a `git status` listájában.

The API key is **never** stored in the code or the Git repo - it lives in a
`.env` file, which `.gitignore` excludes from version control. Always double
check before pushing that `.env` does not show up in `git status`.

## Lehetséges további fejlesztések / Possible next steps

- Streamlit vagy Gradio felület a CLI helyett
- Több adatforrás (pl. Google Sheets API)
- n8n / Make workflow, ami automatikusan lefuttatja ezt heti riportként
