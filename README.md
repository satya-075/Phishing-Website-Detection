# 🛡️ Phishing Website Detection using Machine Learning

A **Data Science and Machine Learning** project that detects whether a website URL is **Legitimate** or **Phishing** by analyzing URL-based features using a trained Machine Learning model.

# Introduction

Phishing websites are designed to steal sensitive user information such as usernames, passwords, banking details, and personal information by imitating legitimate websites.

This project uses Machine Learning to analyze URL characteristics and predict whether a website is safe or phishing. The application provides real-time predictions through a simple Flask web interface.

## Problem Statement

Cybercriminals create phishing websites that closely resemble legitimate websites to deceive users into revealing confidential information. Identifying such websites manually is difficult, especially for non-technical users.

## Solution

This project extracts important URL-based features and uses a trained Machine Learning model to classify a website as **Legitimate** or **Phishing**. Users simply enter a website URL, and the system instantly predicts whether the website is safe.

## Features

* **Machine Learning Prediction**

  Predicts whether a website is Legitimate or Phishing.

* **URL Feature Extraction**

  Extracts important URL characteristics for analysis.

* **Real-Time Detection**

  Instantly analyzes user-provided URLs.

* **Confidence Score**

  Displays the confidence level of every prediction.

* **Simple User Interface**

  Easy-to-use web interface built using Flask.

## Data Science & Machine Learning Workflow

1. Dataset Collection
2. Data Preprocessing
3. URL Feature Extraction
4. Feature Selection
5. Model Training
6. Model Evaluation
7. Model Deployment using Flask
8. Real-Time Prediction

## URL Features Used

- URL Length
- Domain Length
- HTTPS Status
- IP Address Detection
- URL Shortener Detection
- Suspicious Keywords
- Special Character Detection
- Domain-Based Features

## Benefits

* Detects suspicious website URLs quickly.
* Helps users identify phishing websites.
* Demonstrates practical use of Machine Learning for cybersecurity.
* Provides real-time prediction through a web application.
* Easy to understand and use.

## Technologies Used

**Programming Language:** Python

**Machine Learning:** Scikit-learn

**Data Science Libraries:** Pandas, NumPy, Joblib

**Web Framework:** Flask

**Frontend:** HTML, CSS, JavaScript


## Future Enhancements

* Website content analysis
* WHOIS information analysis
* SSL certificate validation
* Domain reputation checking
* Blacklist API integration
* Deep Learning-based phishing detection

## Project Architecture

The project follows a Machine Learning deployment architecture.

### User Flow

1. User opens the web application.
2. User enters a website URL.
3. URL features are extracted.
4. The trained Machine Learning model analyzes the extracted features.
5. The application predicts whether the website is Legitimate or Phishing.
6. Prediction result and confidence score are displayed to the user.

### System Components:

* **Frontend**

  HTML, CSS, JavaScript

* **Backend**

   Flask (Python)

* **Machine Learning Model**

   Trained using Scikit-learn

* **Feature Extraction Module**

   Extracts URL-based features before prediction.

## Screenshots

### Home Page

![Home Page](Screenshots/checking.png)

### Legitimate Website Detection

![Safe Website](Screenshots/safe.png)

### Phishing Website Detection

![Phishing Website](Screenshots/fake.png)

### GitHub URL Test

![GitHub Test](Screenshots/github.png)

### Existing URL Test

![Existing URL](Screenshots/existingfakeurl.png)

### PhonePe URL Test

![PhonePe Test](Screenshots/phonepayunsafe.png)

### Netflix URL Test

![Netflix Test](Screenshots/netflix.png)
