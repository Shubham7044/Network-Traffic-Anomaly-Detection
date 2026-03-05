# Network Traffic Anomaly Detection using Machine Learning

## Overview

This project presents a **Machine Learning–based Network Intrusion Detection System (NIDS)** designed to identify malicious network activities using flow-based traffic data. The system analyzes network traffic patterns and classifies them into normal or malicious categories such as **DDoS, PortScan, Bot attacks, and multiple Denial-of-Service attacks**.

The model is trained using the **CICIDS2017 dataset**, a widely used cybersecurity dataset that simulates realistic enterprise network traffic scenarios. By leveraging statistical network flow features and a **Random Forest classifier**, the system learns patterns that differentiate benign network behavior from potential cyber threats.

The goal of the project is to demonstrate how **machine learning can be applied to network security to automatically detect anomalous traffic and assist cybersecurity monitoring systems**.

---

## Dataset

**CICIDS2017 Network Intrusion Detection Dataset**

Dataset Link:
https://www.kaggle.com/datasets/sweety18/cicids2017-full-dataset

The dataset contains **over 2.2 million network flow records with 78 extracted features** representing communication statistics between two endpoints in a network.

Each record includes network flow characteristics such as:

* Destination Port
* Flow Duration
* Total Forward Packets
* Total Backward Packets
* Flow Bytes per Second
* Flow Packets per Second
* Packet Length Statistics
* Idle and Active Flow Time Statistics

The **Label** column identifies whether the traffic is benign or represents a specific attack type.

Traffic classes include:

* BENIGN
* Bot
* DDoS
* DoS GoldenEye
* DoS Hulk
* DoS slowloris
* DoS Slowhttptest
* Heartbleed
* Infiltration
* PortScan

These attack categories simulate **real-world network intrusion scenarios**.

---

## Methodology

### Data Preprocessing

The dataset is cleaned and prepared before model training. Key preprocessing steps include:

* Removing unnecessary spaces from column names
* Handling missing values and infinite values
* Converting attack labels into numerical format using label encoding

These steps ensure the dataset contains **consistent numerical features suitable for machine learning algorithms**.

---

### Feature Extraction

The model uses **78 network traffic features** describing packet statistics, flow timing, and communication patterns. These features allow the model to identify behavioral patterns associated with cyber attacks.

---

### Train-Test Split

To evaluate the model reliably, the dataset is divided into:

* **80% Training Data**
* **20% Testing Data**

This ensures the model is tested on **previously unseen network traffic samples**.

---

### Model Selection

The classification model used is a **Random Forest Classifier**.

Random Forest is chosen because it:

* Performs well on structured datasets
* Handles complex nonlinear relationships
* Is resistant to overfitting
* Provides strong performance in classification tasks

The trained model learns patterns in network traffic that indicate whether the flow represents **normal activity or a potential intrusion**.

---

## Model Performance

The model is evaluated using multiple metrics including **Precision, Recall, F1-score, Accuracy, and a Confusion Matrix**.

### Classification Results

| Class            | Precision | Recall | F1 Score | Support |
| ---------------- | --------- | ------ | -------- | ------- |
| BENIGN           | 1.00      | 1.00   | 1.00     | 334570  |
| Bot              | 0.62      | 0.01   | 0.03     | 373     |
| DDoS             | 1.00      | 1.00   | 1.00     | 25484   |
| DoS GoldenEye    | 1.00      | 0.92   | 0.96     | 2043    |
| DoS Hulk         | 1.00      | 1.00   | 1.00     | 46006   |
| DoS slowloris    | 1.00      | 0.96   | 0.98     | 1127    |
| DoS Slowhttptest | 1.00      | 0.97   | 0.98     | 1115    |
| Heartbleed       | 1.00      | 1.00   | 1.00     | 3       |
| Infiltration     | 0.00      | 0.00   | 0.00     | 10      |
| PortScan         | 0.99      | 1.00   | 1.00     | 31675   |

### Overall Performance

* **Accuracy:** ~100%
* **Macro F1 Score:** 0.79
* **Weighted F1 Score:** 1.00

Lower scores for some classes occur because **certain attack types have extremely small sample sizes in the dataset**.

---

## Confusion Matrix

The confusion matrix visualizes the relationship between **actual traffic labels and model predictions**. Most predictions appear along the **diagonal**, indicating correct classification for the majority of network flows.

![Confusion Matrix](assets/confusion_matrix.png)

This demonstrates the model's ability to **accurately detect various network attack patterns**.

---

## Interactive Prediction System

The project includes an **interactive command-line intrusion detection system** that allows users to input network traffic features and receive a prediction.

Example:

```
=== Network Traffic Intrusion Detection ===

Destination Port: 80
Flow Duration: 500
Total Fwd Packets: 30
Total Backward Packets: 10
Flow Bytes/s: 400
Flow Packets/s: 55
```

Prediction Output:

```
Predicted Traffic Type: BENIGN
```

The system loads the trained model and determines whether the traffic represents **normal activity or a potential cyber attack**.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Joblib

---

## Key Features

* End-to-end machine learning pipeline for intrusion detection
* Network traffic anomaly detection using real cybersecurity data
* Data preprocessing and feature engineering
* Random Forest model for attack classification
* Performance evaluation using industry standard metrics
* Confusion matrix visualization
* Interactive prediction interface for network traffic classification
* Production-style model artifact management

---

## Applications

This system demonstrates how machine learning can support:

* **Network Intrusion Detection Systems (NIDS)**
* **Cybersecurity monitoring platforms**
* **Automated network threat detection**
* **Security analytics and anomaly detection**

Such models help security teams identify suspicious network behavior in **large-scale enterprise environments**.

---

## Conclusion

This project demonstrates the development of a **machine learning–based network intrusion detection system** capable of identifying multiple types of cyber attacks using network traffic data.

Using the **CICIDS2017 dataset and a Random Forest classifier**, the model effectively learns traffic behavior patterns and detects malicious activity with high accuracy.

The project showcases a complete workflow including **data preprocessing, model training, evaluation, and real-time prediction**, illustrating how machine learning techniques can be applied to **real-world cybersecurity problems**.
