import firebase_admin
import streamlit as st
from firebase_admin import credentials, firestore

if not firebase_admin._apps:

    # Cloud deployment: use Streamlit Secrets
    try:
        firebase_secrets = dict(st.secrets["firebase_service_account"])
        cred = credentials.Certificate(firebase_secrets)

    # Local development: use local service account file
    except Exception:
        cred = credentials.Certificate("serviceAccountKey.json")

    firebase_admin.initialize_app(cred)

db = firestore.client()
