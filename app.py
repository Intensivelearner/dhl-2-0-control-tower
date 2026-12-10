from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="DHL 2.0 | Intelligent Shipment Control Tower", page_icon="📦", layout="wide", initial_sidebar_state="collapsed")

# Keep the original HTML/JavaScript simulation and validation evidence intact.
st.markdown("""<style>
.block-container {padding: 0.5rem 0.75rem 0; max-width: 100%;}
[data-testid="stHeader"] {background: transparent;}
</style>""", unsafe_allow_html=True)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=False)
