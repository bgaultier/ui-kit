"""Démo minimale du thème Gradio « La Suite numérique »."""

import gradio as gr

from theme import theme


def repeat(name, count):
    return (name + " ") * count


with gr.Blocks() as demo:
    gr.Markdown("# Thème La Suite numérique")
    with gr.Row():
        name = gr.Textbox(label="Nom", placeholder="Votre nom")
        count = gr.Slider(label="Répétitions", minimum=0, maximum=10, step=1, value=3)
    with gr.Row():
        submit = gr.Button("Envoyer", variant="primary")
        clear = gr.Button("Effacer", variant="secondary")
    output = gr.Textbox(label="Résultat")
    submit.click(repeat, [name, count], output)
    clear.click(lambda: ("", 0, ""), None, [name, count, output])


if __name__ == "__main__":
    demo.launch(theme=theme)
