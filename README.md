# 🤖 AI Üzleti Elemző Asszisztens / AI Business Insights Assistant

**[HU]** Egy Python-alapú AI automatizációs eszköz, amely nyers üzleti adatokat dolgoz fel, és a Google Gemini nyelvi modell segítségével emberi nyelvű, vezetői szintű riportokat generál. A projekt a gyakorlati adatfeldolgozást, a prompt tervezést (prompt engineering) és az API integrációt mutatja be.

**[EN]** A Python-based AI automation tool that processes raw business datasets and generates human-readable, executive-level reports using a Large Language Model (Google Gemini). This project demonstrates practical data processing, prompt engineering, and API integration.

---

## ⚙️ Jellemzők / Features

**[HU]**
* **Adatelemzés:** A `pandas` könyvtárat használja a nyers CSV adatok feldolgozására és a bevételi mutatók kiszámítására.
* **AI Integráció:** Kapcsolódik a Google Gemini API-hoz a feldolgozott adatok elemzéséhez.
* **Prompt Fejlesztés:** Tartalmaz egy prompt labort (`prompt_lab.py`) a különböző AI utasítások tesztelésére.
* **Automatizált Riportálás:** Strukturált üzleti riportokat generál és ment el Markdown fájlként.

**[EN]**
* **Data Analysis:** Uses `pandas` to process raw CSV data and calculate revenue metrics.
* **AI Integration:** Connects to the Google Gemini API to analyze the processed data.
* **Prompt Engineering:** Includes a prompt lab (`prompt_lab.py`) to test different AI instructions.
* **Automated Reporting:** Generates structured business reports and saves them as Markdown files.

---

## 🚀 Gyors indulás / Quick Start

### 1. Ingyenes API kulcs szerzése / Get a free API key
**[HU]** Látogass el a [Google AI Studio](https://aistudio.google.com/) oldalra, lépj be a Google fiókoddal, és kattints a "Create API key" gombra. (Nem szükséges bankkártya).
**[EN]** Go to [Google AI Studio](https://aistudio.google.com/), log in with your Google account, and click "Create API key". (No credit card needed).

### 2. Projekt beállítása / Project Setup
```bash
git clone <your-github-repo-url>
cd ai-uzleti-elemzo

# Virtuális környezet létrehozása és aktiválása / Create and activate virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# Függőségek telepítése / Install dependencies
pip install -r requirements.txt

# Környezeti változók beállítása / Set up environment variables
cp .env.example .env
