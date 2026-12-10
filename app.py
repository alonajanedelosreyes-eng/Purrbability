from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Purrbability", page_icon="🐱", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>
[data-testid="stHeader"], [data-testid="stToolbar"] {display:none;}
[data-testid="stMainBlockContainer"] {padding:0; max-width:100%;}
iframe {display:block; width:100%; border:0; height:100dvh !important;}
</style>""", unsafe_allow_html=True)
html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
components.html(html, height=1000, scrolling=True)
