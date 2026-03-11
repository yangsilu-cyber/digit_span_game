# Digit Span Test Game

An English web-based **digit span (forward) test** for cognitive screening, implemented with **HTML + JavaScript frontend** and a **Flask (Python) backend**.

The game:

- Shows a sequence of digits (e.g., `3-8-2`) on screen.
- Then enables a 1–9 on-screen keypad for the participant to reproduce the sequence **in order**.
- Starts at **3 digits**; after **2 correct trials at the same length**, the length increases by 1.
- The test **terminates on the first incorrect reproduction**.
- Records for every trial:
  - `trial_id`
  - `digit_sequence`
  - `correct` (true/false)
  - `response_time_ms` (from the first keypad click to the last click)
- Computes the **final score** as the **maximum digit length with a correct reproduction**.
- Allows exporting all trial data as a **CSV file** via the Flask backend.

## Setup

```bash
cd /Users/yangsilu/Desktop/STME4903
pip install -r requirements.txt
```

## Run the app

```bash
python app.py
```

Then open the printed URL in your browser (usually `http://127.0.0.1:5000/`).

## CSV export

After at least one trial is completed, click **“Export CSV”** on the page.
The browser will download a CSV file containing all trials with the fields:

- `trial_id`
- `digit_sequence`
- `correct`
- `response_time_ms`

