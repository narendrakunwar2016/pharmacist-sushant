# Pharmacist Sushant

A **free, mobile-friendly D.Pharm / Pharmacy Assistant licence exam preparation web app** designed for students preparing for the Nepal Pharmacy Council (NPC) licensing examination.

**Live demo:** publish your own copy with GitHub Pages using the steps below.

![Dashboard preview](docs/preview.jpg)

## Features

- 112 **original sample MCQs** organized in 8 NPC-syllabus subject areas, each with a correct answer and explanation.
- Subject-wise untimed practice with instant explanations.
- Mixed 15-question quick practice; review unresolved mistakes and saved questions.
- 25 / 50 / 100 question **timed practice mocks** with question navigator, flags and auto-submission.
- Detailed scoring, skipped/incorrect answer review and past attempt history.
- Bookmarks, subject coverage and accuracy reports.
- Local storage + export/import progress JSON. No login, backend, analytics, accounts or paid services.
- Installable progressive web app (PWA), available offline after the first successful online load.
- Responsive design for desktop and smartphones, keyboard shortcuts (1–4 or A–D to answer; arrow keys for navigation).
- No dependencies, bundler, database or build command required.
- Built-in Node validation script and GitHub Actions workflow to catch malformed questions on every push.

> **Important:** This is an independent educational practice app, **not affiliated with or endorsed by the Nepal Pharmacy Council**. Questions are original study items, not copies of official past papers. Practice mock counts, durations and scoring are **not claims about official exam format or passing marks**. Always verify requirements against current NPC notices and syllabus.

## Launch locally

For a simple local preview, open `index.html` in your browser. To also test the installable/offline PWA, use a local server (service workers do not run under `file://`):

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Publish to GitHub Pages (no coding/build step)

1. Create a **public GitHub repository**, for example `pharmacist-sushant`.
2. Upload **all files and folders** inside this project to the repository's root (keep `index.html` at the top level). You can use GitHub's **Add file → Upload files** UI or `git push`.
3. Open repository **Settings → Pages**.
4. Choose **Deploy from a branch**, branch `main`, folder `/(root)`, and **Save**.
5. Your URL will be `https://YOUR-USERNAME.github.io/pharmacist-sushant/` (the exact Pages URL is shown in GitHub Settings).
6. On Android, open the live HTTPS URL in Chrome and choose **Install app** / **Add to Home Screen**. On iPhone, open it in Safari, tap **Share → Add to Home Screen**.

### Using Git

```bash
git init
git add .
git commit -m "Initial Pharmacist Sushant web app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/pharmacist-sushant.git
git push -u origin main
```

Create the empty repository first; replace `YOUR-USERNAME` with your GitHub username.

## Customize or add questions

The question bank is defined in `data/questions.js` as `window.PHARMAPREP_DATA` and provided in editable JSON form in `data/questions.json`. The helper script `data/make_questions.py` is the source of the initial questions. For bulk edits, edit the Python source and run it to regenerate both files, or carefully edit `questions.json` then generate `questions.js` using the snippet below:

```python
import json
from pathlib import Path
folder = Path('data')
obj = json.loads((folder/'questions.json').read_text(encoding='utf-8'))
(folder/'questions.js').write_text('window.PHARMAPREP_DATA = ' + json.dumps(obj,ensure_ascii=False,indent=2) + ';\n', encoding='utf-8')
```

Question format:

```json
{
  "id": "Q113",
  "subject": "pharmacology",
  "question": "Your original question goes here?",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "answer": 1,
  "explanation": "Why Option B is correct.",
  "level": "Core"
}
```

`answer` is **zero-based** (0 means A, 1 means B, etc.). Valid subject IDs: `pharmacology`, `pharmaceutics`, `chemistry`, `pharmacognosy`, `hospital`, `community`, `law`, `public`. Keep question IDs unique and stable to preserve learners' existing progress.

**Important:** When publishing changed assets, increment `CACHE_VERSION` in `sw.js` to refresh offline installations. Updates will load when connected to the internet. No GitHub API keys or secrets are needed.

## Official reference links

- [NPC syllabus page](https://nepalpharmacycouncil.org.np/syllabus)
- [NPC Diploma in Pharmacy syllabus PDF](https://nepalpharmacycouncil.org.np/storage/bod/68bb2043-bcd6-471b-bbd9-fbad4adb036c.pdf)
- [NPC Pharmacy Assistant model questions PDF](https://nepalpharmacycouncil.org.np/storage/bod/7a39f8ba-5ce0-45c2-b783-e886cd9b832c.pdf)

The original practice content in this app is informed by publicly listed subject areas, not extracted from the model-question file. **Before making this a high-stakes public study resource, have a qualified pharmacy educator review the content for accuracy and syllabus currency.**

## Validate questions

With Node.js installed, run `node tests/validate_questions.mjs` to check question IDs, topics, answer indices, and explanations. GitHub Actions also runs this validation after each push to the main branch.

## Storage and privacy

Bookmarks, answer analytics, attempts, and active sessions are stored via `localStorage` in the learner's **own browser**. Data is not synchronized across devices. Users can export/import backups from **Settings**. Clearing site data removes stored progress. For multi-user accounts, leaderboards, cloud sync or admin editing, a future backend would be required.

## Project structure

```text
pharmacist-sushant/
├── index.html                 # App shell
├── styles.css                 # Responsive design
├── app.js                     # Quiz engine and pages
├── data/
│   ├── questions.js          # Browser-loaded question bank
│   ├── questions.json        # Human-editable question bank
│   └── make_questions.py     # Original MCQ generator/source
├── icons/
│   ├── icon.svg
│   ├── icon-192.png
│   └── icon-512.png
├── manifest.webmanifest      # PWA manifest
├── sw.js                     # Offline service worker
├── tests/validate_questions.mjs  # Content validation
├── .github/workflows/validate.yml # CI checks on pushes
├── docs/preview.jpg            # Screenshot
├── README.md
└── LICENSE
```

## Licence

MIT License. See [LICENSE](LICENSE).
