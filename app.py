# app.py - stand-alone Flower Identifier app (run with: python app.py)
import json

import numpy as np
import tensorflow as tf
import gradio as gr

IMG_SIZE = (224, 224)
THRESHOLD = 0.80   # chosen from the threshold table on the test set (see MODEL_CARD.md)

model = tf.keras.models.load_model("flower_model.keras")
class_names = json.load(open("class_names.json"))


def classify(img):
    if img is None:
        return {}, "Please upload a photo."
    x = tf.image.resize(np.array(img, dtype="float32"), IMG_SIZE)[None, ...]
    p = model.predict(x, verbose=0)[0]
    scores = {c: float(v) for c, v in zip(class_names, p)}
    best = max(scores, key=scores.get)
    if scores[best] >= THRESHOLD:
        msg = f"Best match: **{best}** ({scores[best]:.0%} confident)."
    else:
        msg = ("**Not sure.** This may not be one of the 5 flowers I know "
               "(daisy, dandelion, rose, sunflower, tulip). Try a clear close-up.")
    return scores, msg


gr.Interface(
    fn=classify,
    inputs=gr.Image(type="pil", image_mode="RGB", label="Upload a flower photo"),
    outputs=[gr.Label(num_top_classes=3, label="Top predictions"), gr.Markdown()],
    title="Flower Identifier",
    description="Recognises 5 flowers: daisy, dandelion, rose, sunflower and tulip. "
                "Not for deciding whether any plant is safe to eat or touch.",
).launch()
