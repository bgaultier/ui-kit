# Thème Gradio « La Suite numérique »

Thème [Gradio](https://gradio.app) généré à partir des tokens Cunningham du
dépôt (`packages/ui-tokens/src/lib/cunningham-tokens.ts`) :

- **Couleurs** : la teinte primaire est la palette `brand`, la secondaire la
  palette `blue-1` et la neutre la palette `gray` (niveaux 050 à 950).
- **Tailles** : échelles d'espacement, de rayon et de texte dérivées des
  `spacings` et des `font.sizes` des tokens.
- **Police** : `Roboto Flex` (Google Fonts) avec repli `sans-serif`.
- **Modes clair / sombre** : les tokens contextuels des thèmes `default` et
  `dark` alimentent respectivement les variables standard et `_dark`
  (surfaces, textes, bordures, boutons primaire/secondaire, champs, curseur,
  erreurs).

## Utilisation

```bash
pip install gradio
```

```python
import gradio as gr
from theme import theme

with gr.Blocks() as demo:
    gr.Textbox(label="Bonjour")

demo.launch(theme=theme)
```

L'application Gradio prête à l'emploi est [`app.py`](./app.py) (point
d'entrée conventionnel) ; elle applique le thème via `demo.launch(theme=theme)` :

```bash
python app.py
```
