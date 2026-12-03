import streamlit as st
import pandas as pd

from hematology_data import CBC_RANGES, SMEAR_FINDINGS, NOTES, QUESTIONS
from utils import classify_cbc, calculate_indices, score_quiz

st.set_page_config(page_title="Hematology Learning App", page_icon="🩸", layout="wide")

st.title("🩸 Hematology Learning Application")
st.caption("Educational reference for Medical Laboratory Technology (MLT) students")
st.warning(
    "Educational use only. Reference intervals vary by laboratory, method, age, pregnancy "
    "and population. This app does not diagnose disease or replace professional interpretation."
)

page = st.sidebar.radio(
    "Navigate",
    ["Home", "CBC Reference & Interpretation", "RBC Indices Calculator",
     "Peripheral Smear Atlas", "Study Notes", "MCQ Quiz"]
)

if page == "Home":
    st.header("Welcome")
    st.write(
        "Use this application to revise routine hematology topics, review common CBC "
        "reference intervals, explore peripheral smear findings and practise MCQs."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Learning modules", "5")
    c2.metric("Quiz questions", str(len(QUESTIONS)))
    c3.metric("External API required", "No")
    st.subheader("Modules")
    st.markdown(
        "- **CBC Reference & Interpretation:** review common adult reference intervals.\n"
        "- **RBC Indices Calculator:** calculate MCV, MCH and MCHC from entered values.\n"
        "- **Peripheral Smear Atlas:** revise selected red cell, white cell and platelet findings.\n"
        "- **Study Notes:** concise revision notes.\n"
        "- **MCQ Quiz:** practise and check your score."
    )

elif page == "CBC Reference & Interpretation":
    st.header("CBC Reference Values")
    df = pd.DataFrame(CBC_RANGES)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.caption("Illustrative adult intervals only; always use the reporting laboratory's validated range.")

    st.subheader("Educational CBC review")
    col1, col2 = st.columns(2)
    with col1:
        hb = st.number_input("Hemoglobin (g/dL)", min_value=0.0, max_value=30.0, value=13.0, step=0.1)
        wbc = st.number_input("WBC count (×10⁹/L)", min_value=0.0, max_value=500.0, value=7.0, step=0.1)
    with col2:
        platelets = st.number_input("Platelet count (×10⁹/L)", min_value=0.0, max_value=2000.0, value=250.0, step=1.0)
        sex = st.selectbox("Reference group for hemoglobin", ["Male", "Female"])
    if st.button("Review values", type="primary"):
        results = classify_cbc(hb, wbc, platelets, sex)
        for item in results:
            st.write("• " + item)
        st.info("This is a simple educational flagging tool, not a clinical interpretation.")

elif page == "RBC Indices Calculator":
    st.header("RBC Indices Calculator")
    st.write("Enter CBC values in the units shown.")
    col1, col2, col3 = st.columns(3)
    with col1:
        hb = st.number_input("Hemoglobin (g/dL)", min_value=0.1, max_value=30.0, value=12.0, step=0.1)
    with col2:
        rbc = st.number_input("RBC count (million/µL)", min_value=0.01, max_value=15.0, value=4.5, step=0.1)
    with col3:
        hct = st.number_input("Hematocrit (%)", min_value=0.1, max_value=80.0, value=36.0, step=0.1)
    if st.button("Calculate indices", type="primary"):
        result = calculate_indices(hb, rbc, hct)
        a, b, c = st.columns(3)
        a.metric("MCV", f'{result["MCV"]:.1f} fL')
        b.metric("MCH", f'{result["MCH"]:.1f} pg')
        c.metric("MCHC", f'{result["MCHC"]:.1f} g/dL')
        st.caption("Formulas: MCV = Hct × 10 / RBC; MCH = Hb × 10 / RBC; MCHC = Hb × 100 / Hct.")
        st.warning("Check units and analyzer results before use. Calculated indices are for learning only.")

elif page == "Peripheral Smear Atlas":
    st.header("Peripheral Blood Smear Atlas")
    category = st.selectbox("Select category", sorted(set(x["category"] for x in SMEAR_FINDINGS)))
    rows = [x for x in SMEAR_FINDINGS if x["category"] == category]
    for item in rows:
        with st.expander(item["finding"]):
            st.write("**Description:** " + item["description"])
            st.write("**Common associations:** " + item["associations"])
    st.caption("Morphology must be interpreted with clinical details and other laboratory findings.")

elif page == "Study Notes":
    st.header("Hematology Study Notes")
    topic = st.selectbox("Choose topic", list(NOTES.keys()))
    st.markdown(NOTES[topic])

elif page == "MCQ Quiz":
    st.header("Hematology MCQ Quiz")
    st.write("Choose one answer for each question, then submit.")
    answers = {}
    for i, q in enumerate(QUESTIONS):
        st.markdown(f"**Q{i+1}. {q['question']}**")
        answers[i] = st.radio(
            f"Answer for question {i+1}",
            q["options"],
            index=None,
            key=f"quiz_{i}",
            label_visibility="collapsed"
        )
    if st.button("Submit quiz", type="primary"):
        score, details = score_quiz(answers, QUESTIONS)
        st.success(f"Your score: {score} / {len(QUESTIONS)}")
        for detail in details:
            if detail["correct"]:
                st.write(f"✅ Q{detail['number']}: Correct")
            else:
                st.write(
                    f"❌ Q{detail['number']}: Correct answer — "
                    f"{detail['answer']}"
                )
                st.caption(detail["explanation"])
