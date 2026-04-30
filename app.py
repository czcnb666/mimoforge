from __future__ import annotations
from pathlib import Path
import streamlit as st

from mimoforge.config import Settings
from mimoforge.pipeline import MimoForgePipeline

st.set_page_config(page_title="MimoForge", page_icon="🧰", layout="wide")
st.title("MimoForge")
st.caption("From one-line idea to runnable GitHub project.")

idea = st.text_area("Project idea", value="Build a simple expense tracker for students", height=120)
provider = st.selectbox("Provider", ["mock", "openai-compatible"])
output_name = st.text_input("Output folder", value="outputs/streamlit_demo")

if st.button("Generate project"):
    with st.spinner("Running agent workflow..."):
        settings = Settings.from_env()
        pipeline = MimoForgePipeline(settings, provider_override=provider)
        result = pipeline.run(idea, Path(output_name))
    st.success("Generation finished.")
    st.subheader("Generated files")
    st.code(result["tree"])
    st.subheader("Validation")
    st.json(result["validation"])
    st.subheader("Project plan")
    st.json(result["plan"])
    st.info(f"Open the output directory: {result['output_dir']}")
