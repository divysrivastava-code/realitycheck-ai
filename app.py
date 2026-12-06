import json
from pathlib import Path
import streamlit as st
from engine import assess

st.set_page_config(page_title="realitycheck-ai", layout="wide")
st.title("realitycheck-ai")
st.caption("v0.1 · local rule-based prototype")
st.info("Structures user-supplied claims, evidence, assumptions and resource constraints. Returns conservative decision gates without arbitrary numerical confidence scores. Does not autonomously research or verify claims, and is not professional advice.")
raw = st.text_area("Edit the example input (JSON)", (Path(__file__).parent/"examples"/"sample.json").read_text(encoding="utf-8"), height=360)
if st.button("Evaluate"):
    try:
        data = json.loads(raw)
        result = assess(data['claims'], data['budget'], data['estimated_cost'], data['hours_available'], data['hours_required'])
        st.session_state["result"] = result
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        st.session_state.pop("result", None)
        st.error(f"Invalid input: {exc}")
if "result" in st.session_state:
    st.json(st.session_state["result"])
    st.download_button("Download result", json.dumps(st.session_state["result"],indent=2),"result.json","application/json")
