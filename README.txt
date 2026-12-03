# COVID-19 Health & Severity Portal

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this folder.
3. Run: `pip install -r requirements.txt`
4. Run: `streamlit run app.py`

## Deploy online with Streamlit Community Cloud
1. Create/sign in to GitHub and create a new **public** repository.
2. Upload `app.py` and `requirements.txt` to the repository root.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app**, select your repository, branch `main`, and file `app.py`.
5. Click **Deploy**. Streamlit will provide a shareable `*.streamlit.app` URL.

## Important
This is an educational demonstration. Do not enter real patient-identifying or sensitive health data. The forms only display submitted values during the current app session; they do not create secure medical records or persist data.

The existing Logistic Regression model uses only age and gender. The dataset does not include medical history, operations, allergies, medication, symptoms or vaccination. The model is not clinically validated and must not be used for diagnosis or treatment decisions.
