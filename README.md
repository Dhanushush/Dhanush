# Hematology Learning Application

A beginner-friendly, GitHub-ready Python project for MLT students. Built with Streamlit.

## Features
- Illustrative adult CBC reference intervals
- Simple educational CBC flagging
- RBC indices calculator (MCV, MCH, MCHC)
- Peripheral smear morphology atlas
- Hematology revision notes
- MCQ quiz with score and explanations

## Project files

```text
hematology_app/
├── app.py
├── hematology_data.py
├── utils.py
├── requirements.txt
└── README.md
```

## Run locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
6. Start the application:
   ```bash
   streamlit run app.py
   ```

Streamlit will display a local URL, usually `http://localhost:8501`.

## Deploy using GitHub and Streamlit Community Cloud

1. Create a new GitHub repository.
2. Upload all five project files to the repository root.
3. Open Streamlit Community Cloud and connect your GitHub account.
4. Select the repository and branch.
5. Set the main file path to `app.py`.
6. Deploy.

## Important educational note

This project is an educational learning aid, not a clinical decision-support system. Reference intervals are illustrative adult examples and vary between laboratories and populations. Do not use the simplified flags or calculated indices to diagnose or manage patients. Use validated laboratory procedures, local reference intervals and qualified professional review.
