import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="COVID-19 Health & Severity Portal", page_icon="🩺", layout="wide")

st.markdown("""
<style>
.main {background-color: #f7f9fc;}
[data-testid="stSidebar"] {background-color: #eef3f8;}
h1, h2, h3 {color: #17324d;}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🩺 Health Portal")
page = st.sidebar.radio("Navigate", [
    "Home", "Patient Profile", "Medical History", "COVID-19 Assessment",
    "Data Analytics", "ML Model", "COVID-19 Information"
])

st.sidebar.caption("Educational project • Not a medical service")

if page == "Home":
    st.title("COVID-19 Health & Severity Portal")
    st.subheader("A health-information and data-analysis project")
    st.write("A single place to explore a sample patient profile, record health-history information during this session, view COVID-19 dataset analytics, and understand the project's machine-learning analysis.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Dataset records", "9,131")
    c2.metric("Model accuracy", "78.93%")
    c3.metric("Model inputs", "Age & gender")
    st.info("This is an educational demonstration. It does not diagnose COVID-19, estimate an individual's clinical risk, or replace a healthcare professional.")
    st.markdown("### Explore the portal")
    st.write("- **Patient Profile:** enter basic demographic details.")
    st.write("- **Medical History:** record conditions, surgeries, allergies and medicines in this session.")
    st.write("- **COVID-19 Assessment:** note symptoms, vaccination and hospitalization history.")
    st.write("- **Data Analytics:** upload the project dataset to explore its records.")
    st.write("- **ML Model:** review the actual results and limitations of the current model.")

elif page == "Patient Profile":
    st.title("Patient Profile")
    st.caption("Demo form only. Do not enter real identifying or sensitive medical information.")
    with st.form("profile"):
        a, b = st.columns(2)
        name = a.text_input("Name / demo label", placeholder="Demo Patient 01")
        patient_id = b.text_input("Patient ID", placeholder="DEMO-001")
        age = a.number_input("Age", min_value=0, max_value=120, value=25)
        gender = b.selectbox("Gender", ["Prefer not to say", "Female", "Male", "Other"])
        height = a.number_input("Height (cm)", min_value=0.0, max_value=250.0, value=0.0)
        weight = b.number_input("Weight (kg)", min_value=0.0, max_value=350.0, value=0.0)
        blood = st.selectbox("Blood group", ["Not provided", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"])
        submitted = st.form_submit_button("Save for this session")
    if submitted:
        st.success("Profile details recorded in this app session only.")
        st.write({"Demo label": name, "Patient ID": patient_id, "Age": age, "Gender": gender,
                  "Height (cm)": height, "Weight (kg)": weight, "Blood group": blood})

elif page == "Medical History":
    st.title("Medical History")
    st.caption("Use fictional/demo information only. Entries are not stored in a medical record.")
    with st.form("history"):
        conditions = st.multiselect("Previous/current conditions", ["Diabetes", "Asthma", "Hypertension", "Heart disease", "Kidney disease", "Other / not listed"])
        surgeries = st.text_area("Past surgeries or operations")
        allergies = st.text_area("Known allergies")
        family = st.text_area("Family medical history")
        current_meds = st.text_area("Ongoing medications (name, dose and frequency)")
        past_meds = st.text_area("Previous medications")
        submitted = st.form_submit_button("Save for this session")
    if submitted:
        st.success("History recorded for this session.")
        st.write("Conditions:", ", ".join(conditions) if conditions else "None selected")
        for label, value in [("Surgeries", surgeries), ("Allergies", allergies), ("Family history", family),
                             ("Ongoing medications", current_meds), ("Previous medications", past_meds)]:
            st.markdown(f"**{label}:** {value or 'Not provided'}")

elif page == "COVID-19 Assessment":
    st.title("COVID-19 Health Assessment")
    st.caption("This is a symptom-recording demonstration, not a diagnostic assessment.")
    with st.form("assessment"):
        symptoms = st.multiselect("Symptoms", ["Fever", "Cough", "Fatigue", "Sore throat", "Loss of taste or smell", "Breathing difficulty", "Body aches", "Headache"])
        onset = st.text_input("When did symptoms begin?")
        previous = st.radio("Previous COVID-19 infection?", ["No", "Yes", "Not sure"])
        vaccine = st.selectbox("Vaccination status", ["Not provided", "Not vaccinated", "Partially vaccinated", "Fully vaccinated", "Booster received"])
        hospitalized = st.radio("Previous hospitalization for COVID-19?", ["No", "Yes", "Not sure"])
        notes = st.text_area("Additional notes (demo only)")
        submitted = st.form_submit_button("Submit assessment")
    if submitted:
        st.success("Assessment details recorded for this session.")
        st.write({"Symptoms": symptoms, "Symptom onset": onset, "Previous infection": previous,
                  "Vaccination": vaccine, "Previous hospitalization": hospitalized, "Notes": notes})
    st.warning("If someone has severe difficulty breathing, persistent chest pain, new confusion, or another emergency symptom, seek urgent medical care.")

elif page == "Data Analytics":
    st.title("COVID-19 Dataset Analytics")
    st.write("Upload the Excel dataset used in the project. Choose the AGE_GENDER_STATUS sheet if your workbook contains multiple sheets.")
    file = st.file_uploader("Upload DATA SET.xlsx", type=["xlsx", "csv"])
    if file:
        try:
            if file.name.lower().endswith(".csv"):
                df = pd.read_csv(file)
            else:
                book = pd.ExcelFile(file)
                sheet = st.selectbox("Select worksheet", book.sheet_names,
                                     index=book.sheet_names.index("AGE_GENDER_STATUS") if "AGE_GENDER_STATUS" in book.sheet_names else 0)
                df = pd.read_excel(file, sheet_name=sheet)
            st.success(f"Loaded {len(df):,} rows and {len(df.columns)} columns.")
            st.dataframe(df.head(20), use_container_width=True)
            st.markdown("### Missing values")
            st.dataframe(df.isna().sum().rename("Missing values"))
            status_col = "Current Status" if "Current Status" in df.columns else "Recoded Current Status" if "Recoded Current Status" in df.columns else None
            if status_col:
                st.markdown("### Outcome distribution")
                counts = df[status_col].value_counts(dropna=False)
                st.bar_chart(counts)
            age_col = "Age Bracket" if "Age Bracket" in df.columns else "Recoded Age Bracket" if "Recoded Age Bracket" in df.columns else None
            if age_col:
                st.markdown("### Age distribution")
                st.bar_chart(df[age_col].value_counts().sort_index())
            gender_col = "Gender" if "Gender" in df.columns else "Recoded Gender" if "Recoded Gender" in df.columns else None
            if gender_col:
                st.markdown("### Gender distribution")
                st.bar_chart(df[gender_col].value_counts())
        except Exception as e:
            st.error(f"Could not read this file: {e}")
    else:
        st.info("Upload your Excel workbook to view charts and dataset summaries.")

elif page == "ML Model":
    st.title("Machine-Learning Analysis")
    st.write("The project's current model is Logistic Regression using age and gender as inputs.")
    st.metric("Test accuracy", "78.93%")
    st.markdown("### Classification report")
    report = pd.DataFrame({
        "Class": ["Recovered", "Deceased", "Macro average", "Weighted average"],
        "Precision": [0.17, 0.97, 0.57, 0.93],
        "Recall": [0.65, 0.80, 0.72, 0.79],
        "F1-score": [0.27, 0.88, 0.57, 0.84],
        "Support": [106, 1702, None, None]
    })
    st.dataframe(report, hide_index=True, use_container_width=True)
    st.markdown("### Confusion matrix")
    cm = pd.DataFrame([[69, 37], [344, 1358]],
                      index=["Actual recovered", "Actual deceased"],
                      columns=["Predicted recovered", "Predicted deceased"])
    st.dataframe(cm, use_container_width=True)
    st.caption("Class order: Recovered, Deceased. Accuracy and metrics are from the project's existing test split.")
    st.warning("Important limitation: the dataset used for this model contains age, gender, date and outcome fields. It does not include previous conditions, surgeries, allergies, medication, symptoms or vaccination. Those website form fields are not model inputs. This model is an educational analysis, not clinically validated and must not be used for medical decisions.")

elif page == "COVID-19 Information":
    st.title("COVID-19 Information")
    st.write("COVID-19 is an infectious respiratory illness caused by the SARS-CoV-2 virus. Symptoms and severity vary between people.")
    st.markdown("### General precautions")
    st.write("- Stay home when unwell and follow current local public-health guidance.")
    st.write("- Improve indoor ventilation and consider a well-fitting mask in crowded or high-risk settings.")
    st.write("- Wash hands regularly and cover coughs and sneezes.")
    st.write("- Keep vaccinations up to date according to advice from qualified health professionals.")
    st.markdown("### When to seek urgent help")
    st.write("Seek urgent medical attention for severe breathing difficulty, persistent chest pain or pressure, new confusion, inability to stay awake, or other emergency warning signs.")
    st.caption("Information is general and educational. For personal advice, contact a qualified healthcare professional.")
