#Import des librairies necessaires
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

#Definition  du dossier de sortie des données
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"

st.title("🎬 Analyse Generale des Films et evaluations")

