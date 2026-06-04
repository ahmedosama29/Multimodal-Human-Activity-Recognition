# Multimodal-Human-Activity-Recognition

A multimodal Human Activity Recognition (HAR) system for rehabilitation exercise monitoring using wearable sensor data and vision-based pose estimation.

This project combines wearable and visual modalities through multimodal fusion techniques to improve rehabilitation activity recognition performance and support intelligent healthcare systems.

Developed as part of a graduation project and research work in multimodal AI, rehabilitation technologies, and intelligent interactive systems.

---

## Features

* Human pose estimation using MediaPipe
* Wearable sensor data processing
* Multimodal fusion approaches
* Rehabilitation exercise classification
* Early fusion and model fusion experiments
* Data preprocessing and feature extraction
* Performance evaluation and visualization
* Real-time activity understanding pipeline

---

## Tech Stack

* Python
* TensorFlow / PyTorch
* OpenCV
* MediaPipe
* NumPy
* Pandas
* Scikit-learn
* Matplotlib

---

## System Architecture

The system processes wearable sensor signals and visual pose landmarks independently before combining them using multimodal fusion strategies for rehabilitation activity classification.

### Pipeline

1. Collect wearable and visual rehabilitation data
2. Extract pose landmarks using MediaPipe
3. Preprocess and normalize sensor signals
4. Extract temporal and spatial features
5. Apply multimodal fusion techniques
6. Train classification models
7. Evaluate activity recognition performance

---

## Fusion Approaches

### Early Fusion

Sensor and vision features are combined before model training to create a unified multimodal representation.

### Model Fusion

Separate models are trained for wearable and visual modalities and combined during inference to improve robustness and recognition accuracy.

---

## Datasets

This project primarily uses the **MSA-MURD (MSA Multimodal Upper-body Rehabilitation Dataset)**, a multimodal rehabilitation dataset collected and developed as part of our graduation project research.

The dataset was created in collaboration with a physiotherapy expert to ensure realistic rehabilitation exercise execution and clinically relevant movement patterns.

### MSA-MURD Dataset Includes

* Wearable sensor data
* Vision-based rehabilitation exercise recordings
* Human pose landmarks extracted using MediaPipe
* Multiple rehabilitation exercise classes

### Data Preprocessing

The preprocessing pipeline included:

* Signal normalization
* Feature extraction
* Temporal sequence preparation
* Missing value handling
* Synchronization between wearable and visual modalities

The dataset was designed to support research in:

* Human Activity Recognition (HAR)
* Rehabilitation monitoring
* Multimodal fusion
* Intelligent healthcare systems

---

## Additional Benchmark Datasets

To evaluate model robustness and generalization performance, experiments were also conducted using publicly available Human Activity Recognition datasets.

### UI-PRMD Dataset

The UI-PRMD dataset was used for rehabilitation movement analysis and evaluation of exercise recognition performance in physiotherapy-related scenarios.

### UCI-HAR Dataset

The UCI-HAR dataset was used as a benchmark Human Activity Recognition dataset for evaluating model performance and comparing multimodal learning approaches.

These additional experiments helped validate the effectiveness of the proposed multimodal fusion framework across different activity recognition environments.


## Results

The experiments demonstrated that multimodal fusion approaches improved rehabilitation activity recognition performance compared to single-modality systems.

Evaluation metrics included:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion Matrix

### Example Results

| Model         | Accuracy |
| ------------- | -------- |
| Wearable Only | 94.44%      |
| Vision Only   | 97.88%      |
| Early Fusion  | 98.08%      |
| Model Fusion  | 98.38%      |

---

## Repository Structure

```bash
├── notebooks/
├── src/
├── data/
├── results/
├── assets/
├── README.md
└── requirements.txt
```

---

## Demo

The project supports real-time and offline rehabilitation activity analysis using wearable and visual data streams.

Example outputs include:

* Pose tracking
* Exercise classification
* Activity prediction
* Performance visualizations

---

## Research Contribution

This project contributed to published research in multimodal human activity recognition and intelligent rehabilitation systems.

Research topics explored include:

* Multimodal AI
* Human Activity Recognition
* Wearable Computing
* Computer Vision
* Intelligent Interactive Systems
* Healthcare AI

---

## Future Improvements

* Real-time deployment
* Transformer-based architectures
* Mobile application integration
* AI rehabilitation assistant
* LLM-based exercise feedback generation
* Personalized rehabilitation recommendations

---

## Author

Ahmed Hussein

Computer Science Graduate | AI & Computer Vision Enthusiast

Research Interests:

* Multimodal AI
* Human Activity Recognition
* Computer Vision
* Human-Computer Interaction
* Intelligent Interactive Systems
* Healthcare AI

## Author

Saifeldin Naeim

Computer Science Graduate | AI & Machine Learning Research Enthusiast

Research Interests:

* Multimodal AI
* Machine Learning
* Human Activity Recognition
* Computer Vision
* Wearable Computing
* Intelligent Healthcare Systems
