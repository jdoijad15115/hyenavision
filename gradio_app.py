#!/usr/bin/env python3
"""
Top-level Gradio launcher: delegates to `apps.gradio_app` when available.
Provides a minimal fallback if `gradio` or `apps.gradio_app` are missing.
"""
import sys

def _run():
    try:
        # Prefer the project's app if present
        from apps import gradio_app as ga
        if hasattr(ga, 'main'):
            ga.main()
            return
        if hasattr(ga, 'launch'):
            ga.launch()
            return
    except Exception:
        pass

    # Minimal fallback demo
    try:
        import gradio as gr

        def echo(img):
            return "No demo available (original apps/gradio_app not found)"

        iface = gr.Interface(fn=echo, inputs="image", outputs="text")
        iface.launch()
    except Exception as e:
        print("Unable to start Gradio demo:", e)

if __name__ == '__main__':
    _run()
