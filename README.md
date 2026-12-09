# Flower Identifier

Recognises 5 flowers (daisy, dandelion, rose, sunflower, tulip) from photos using
transfer learning with MobileNetV2. Built as the final project of an AI/ML course,
by Aayush Satbhai.

## Data

TensorFlow Flowers, 3,670 photos, licensed CC BY 2.0 (photographer credits are in
`LICENSE.txt` inside the download). The photos are **not** included in this repository.

The TensorFlow Team (2019). Flowers.
http://download.tensorflow.org/example_images/flower_photos.tgz

Split: 70% train (2,569) / 15% validation (550) / 15% test (551), stratified by flower.

## Results

| Model | Validation accuracy | Test accuracy |
| --- | --- | --- |
| Baseline CNN (from scratch) | ~62% | 64.6% |
| MobileNetV2, frozen (feature extraction) | ~88% | not measured |
| MobileNetV2, fine-tuned (final model) | ~90% | 89.8% |

With a confidence threshold of 80%, the app answers 83% of test photos and is
correct on 95.9% of the answers it gives; the rest get "Not sure".

Most mistakes are between roses and tulips, and several other flowers are wrongly
called daisy. See `MODEL_CARD.md` for limitations.

## How to run

1. Open `flower_classifier.ipynb` in Google Colab (Runtime -> Change runtime type -> T4 GPU)
   and use Runtime -> Run all. It downloads the data and trains the models.
2. To run the app locally with the saved model:

```
pip install -r requirements.txt
python app.py
```

`app.py` needs `flower_model.keras` and `class_names.json` in the same folder.

## Limitations

Only 5 flower types, and it always picks one of them unless the confidence threshold
says "Not sure". Not for deciding whether any plant is safe to eat, touch or give to
pets. See `MODEL_CARD.md`.
