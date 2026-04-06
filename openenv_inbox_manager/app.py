import gradio as gr
from scripts.baseline import run

def run_env():
    return "Check console for output"

gr.Interface(fn=run_env, inputs=[], outputs="text").launch()
