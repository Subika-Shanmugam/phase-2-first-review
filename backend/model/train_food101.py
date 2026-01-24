# backend/model/train_food101.py
import os
import argparse
import numpy as np
import tensorflow as tf
import tensorflow_datasets as tfds
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.optimizers import Adam

def prepare_datasets(batch_size=32, img_size=(224,224)):
    """Load food101 from tfds and prepare tf.data pipelines."""
    (train_ds, val_ds), ds_info = tfds.load(
        "food101",
        split=["train", "validation"],
        shuffle_files=True,
        with_info=True,
        as_supervised=True
    )

    num_classes = ds_info.features["label"].num_classes
    class_names = ds_info.features["label"].names

    def _prep(image, label):
        image = tf.image.resize(image, img_size)
        image = tf.cast(image, tf.float32)
        image = tf.keras.applications.mobilenet_v2.preprocess_input(image)
        return image, tf.one_hot(label, num_classes)

    AUTOTUNE = tf.data.AUTOTUNE

    train_ds = train_ds.map(_prep, num_parallel_calls=AUTOTUNE)
    train_ds = train_ds.shuffle(2048).batch(batch_size).prefetch(AUTOTUNE)

    val_ds = val_ds.map(_prep, num_parallel_calls=AUTOTUNE)
    val_ds = val_ds.batch(batch_size).prefetch(AUTOTUNE)

    return train_ds, val_ds, num_classes, class_names

def build_model(num_classes, img_size=(224,224), lr=1e-4):
    base = MobileNetV2(weights="imagenet", include_top=False, input_shape=(*img_size,3))
    base.trainable = False  # freeze base initially

    x = base.output
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    out = layers.Dense(num_classes, activation="softmax")(x)

    model = models.Model(inputs=base.input, outputs=out)
    model.compile(optimizer=Adam(lr), loss="categorical_crossentropy", metrics=["accuracy"])
    return model, base

def fine_tune(model, base, train_ds, val_ds, epochs_finetune=3, lr=1e-5):
    # Unfreeze last blocks for fine-tuning
    base.trainable = True
    # Optionally set some layers trainable/untrainable for speed
    set_trainable = False
    for layer in base.layers:
        if layer.name.startswith("block_13"):  # unfreeze from block_13 onward
            set_trainable = True
        layer.trainable = set_trainable

    model.compile(optimizer=Adam(lr), loss="categorical_crossentropy", metrics=["accuracy"])
    history = model.fit(train_ds, validation_data=val_ds, epochs=epochs_finetune)
    return history

def main(args):
    out_dir = args.output_dir
    os.makedirs(out_dir, exist_ok=True)

    print("Preparing datasets...")
    train_ds, val_ds, num_classes, class_names = prepare_datasets(batch_size=args.batch_size, img_size=(args.img_size, args.img_size))
    print(f"Classes: {num_classes}")

    print("Building model...")
    model, base = build_model(num_classes, img_size=(args.img_size, args.img_size), lr=args.lr)

    print(f"Training for {args.epochs} epochs (initial)...")
    model.fit(train_ds, validation_data=val_ds, epochs=args.epochs)

    if args.finetune_epochs > 0:
        print(f"Fine-tuning for {args.finetune_epochs} epochs...")
        fine_tune(model, base, train_ds, val_ds, epochs_finetune=args.finetune_epochs, lr=args.finetune_lr)

    # Save model and labels
    model_path = os.path.join(out_dir, "food101_model")
    print(f"Saving model to {model_path} ...")
    model.save(model_path, include_optimizer=False)

    labels_path = os.path.join(out_dir, "food101_labels.npy")
    np.save(labels_path, np.array(class_names))
    print(f"Saved labels to {labels_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output_dir", default="../model/food101_artifacts", help="where to save model and labels (relative to this file)")
    parser.add_argument("--epochs", type=int, default=3, help="initial training epochs")
    parser.add_argument("--finetune_epochs", type=int, default=2, help="fine-tuning epochs")
    parser.add_argument("--finetune_lr", type=float, default=1e-5, help="fine-tune learning rate")
    parser.add_argument("--batch_size", type=int, default=32)
    parser.add_argument("--img_size", type=int, default=224)
    parser.add_argument("--lr", type=float, default=1e-4)
    args = parser.parse_args()
    main(args)
