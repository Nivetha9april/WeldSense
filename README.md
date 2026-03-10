This project implements an automated weld detection system using both deep learning and classical computer vision techniques.

1. Dataset Preparation

A custom dataset of weld images was collected and annotated using bounding boxes to identify weld regions. The dataset configuration was defined using a YAML file for training and validation.

2. Deep Learning Model Training

The detection model was trained using YOLOv8 from Ultralytics YOLO.
The model was initialized with pre-trained weights and fine-tuned on the labeled weld dataset.

Training configuration

Model: YOLOv8n

Image Size: 640 × 640

Epochs: 5

Dataset: Custom annotated weld dataset

3. Image Processing and Blending

Additional image processing techniques were implemented using OpenCV.
Two images were loaded, resized to the same dimensions, and blended using alpha-weighted averaging. The results were visualized using Matplotlib.

This blending technique enables visual comparison between weld images and helps highlight structural differences between reference and input samples.

4. Experimental Analysis

The project explores both:

Deep learning based weld detection

Traditional computer vision techniques

This hybrid approach allows evaluation of different methods for automated weld inspection in industrial environments.
