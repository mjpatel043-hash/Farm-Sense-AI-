Optional Custom Keras Model Folder
==================================
Place a trained Teachable Machine Keras export here to add custom local
classification (e.g., for Cotton or Soybean):
- model/model.h5
- model/labels.txt

Built-in Real Model:
FarmSense AI already includes real Hugging Face Vision Transformer
inference (wambugu71/crop_leaf_diseases_vit) for Rice, Wheat, Corn, and Potato.
If model/model.h5 and model/labels.txt are present, the app can also run
your custom Keras classifier!
