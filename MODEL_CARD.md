# Model Card: Flower Identifier

## Model details
- **Model:** MobileNetV2 (pre-trained on ImageNet) with a new 5-class head, fine-tuned
  (top 30 layers, learning rate 1e-5) using TensorFlow/Keras.
- **Input:** colour photo resized to 224 x 224. **Output:** probabilities for 5 classes.
- **Classes:** daisy, dandelion, roses, sunflowers, tulips.
- **Author:** Aayush Satbhai. **Date:** December 2026.

## Intended use
Identifying 5 common flowers in clear photos, as a proof of concept for a
"snap and identify" feature in a plant-nursery shopping app.

## Not intended for
- Any plant other than the 5 above.
- Deciding whether a plant is safe to eat, touch or give to pets.
- Medical or safety decisions of any kind.

## Training data
TensorFlow Flowers: 3,670 photos (daisy 633, dandelion 898, roses 641,
sunflowers 699, tulips 799), licensed CC BY 2.0. Split 70/15/15 stratified
(2,569 train / 550 validation / 551 test). Training used augmentation
(flip, small rotation, zoom, contrast).

## Performance (test set, 551 photos never used for training or tuning)
- Overall accuracy: **89.8%** (baseline CNN from scratch: 64.6%).

| Flower | Precision | Recall | Test photos |
| --- | --- | --- | --- |
| Daisy | 0.804 | 0.947 | 95 |
| Dandelion | 0.968 | 0.904 | 135 |
| Roses | 0.885 | 0.885 | 96 |
| Sunflowers | 0.969 | 0.886 | 105 |
| Tulips | 0.868 | 0.875 | 120 |

**Confidence threshold:** the app says "Not sure" below 80% confidence. On the test
set this gave answers for 83% of photos with 95.9% accuracy on those answers
(no threshold: 100% answered, 89.8% accurate).

## Known limitations
- Only 5 classes. The model always picks one of them; the threshold only partly helps.
  A hibiscus and a red mug were tested: both were caught as "Not sure", but the mug
  scored just under the 80% threshold, so non-flower photos can slip through.
- Roses and tulips are the most confused pair (18 test mistakes between them).
- Daisy is over-predicted: dandelions, sunflowers and tulips are sometimes called
  daisy, giving daisy the lowest precision (0.804). Among the 12 most confident
  mistakes, extreme close-ups, unusual lighting, black-and-white images and
  cluttered or arranged scenes (vase, bucket, cat) were common.
- Mistakes can be very confident (89-98% in the worst 12), so confidence is not a
  guarantee of correctness.
- Some dataset labels look wrong (for example a rose pattern painted on a teacup),
  which limits both training and measured accuracy.
- Confidence is sensitive to small differences in how an image is resized.

## Ethical considerations
- Photos are CC BY 2.0; photographers must be credited if photos are republished.
  This repository does not include the photos.
- Uploaded photos may contain people or private places; do not upload private photos
  to a shared demo link.

## How to report problems
Open an issue on the GitHub repository for this project.
