🌾 Fasal Ilaaj (Crop Cure)

AI-Powered Crop Disease Detection and Treatment System

💡 The Problem Statement

Agriculture is the backbone of many economies, yet crop diseases cause significant yield losses (often 20-40% globally), leading to financial distress for farmers and threatening food security. Traditional methods of diagnosis are slow, require expert intervention, and are often inaccessible to small-scale farmers in remote areas. A fast, accurate, and vernacular-language solution is urgently needed.

✨ Solution: Fasal Ilaaj

Fasal Ilaaj (meaning 'Crop Cure') is a full-stack, AI-driven platform designed to provide instant and accurate diagnosis of crop diseases directly to the farmer's smartphone.

Our solution simplifies the complex process of plant healthcare into three easy steps:

Capture: Farmer takes a picture of the affected leaf/plant using the mobile web app.

Diagnose: Our trained Deep Learning model processes the image to identify the disease.

Cure: The system instantly provides a treatment plan, including required medication, dosage, and localized prevention measures, often available in the farmer's regional language.

🚀 Key Features

Instant Disease Detection: Uses a trained Convolutional Neural Network (CNN) to classify diseases from uploaded images with high accuracy.

Real-time Recommendations: Provides actionable, locally relevant treatment steps (pesticides, nutrient supplements, cultural practices).

Progressive Web App (PWA): Designed for low-bandwidth environments, ensuring fast loading and partial offline capability for previous diagnoses.

Multi-Crop Support: Trained initially on 14 common diseases across 5 major crops (e.g., tomato, potato, maize, etc.).

Intuitive UI/UX: Simple, large-button interface optimized for ease of use by non-technical users.

🛠️ Tech Stack & Architecture

Component

Technology

Role

Frontend

React, Tailwind CSS

Responsive and mobile-first user interface.

Backend API

Flask (Python)

Handles image uploads, authenticates requests, and serves model predictions.

Machine Learning

TensorFlow/Keras, Python

The core CNN model trained on the PlantVillage dataset (or custom dataset).

Database

Firestore

Stores user profiles, historical diagnoses, and expert consultation requests.

Deployment

(Suggest adding your deployment platform, e.g., Vercel, Heroku, Azure)

Hosting the web application and API service.

⚙️ Getting Started

Follow these steps to set up and run the project locally.

Prerequisites

You will need the following software installed:

Node.js (LTS version)

Python (3.8+)

npm or yarn

Installation

Clone the repository:

git clone [https://github.com/YourUsername/Fasal-Ilaaj.git](https://github.com/YourUsername/Fasal-Ilaaj.git)
cd Fasal-Ilaaj


Setup Backend (API/Model):

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install Python dependencies
pip install -r requirements.txt


Setup Frontend (Web App):

cd frontend # or whatever your frontend folder is named
npm install


Running the Project

Start the Backend Server (API):

cd ..
# Ensure virtual environment is active
python app.py
# Server will start on [http://127.0.0.1:5000/](http://127.0.0.1:5000/)


Start the Frontend Application:

cd frontend
npm run dev
# Application will be available on http://localhost:3000/


🧑‍💻 Team

Role

Name

GitHub Profile

Team Lead / AI

Shubh Seth


Team Member 2

Hariom Dubey

Team Member 3

Shashikant Singh

🗺️ Roadmap: What's Next?

We achieved the MVP (Minimum Viable Product) during the hackathon. Future plans include:

Expert Tele-Consultation: Implementing a feature to connect farmers with agricultural experts via chat or video call for complex cases.

Real-time Environmental Data: Integration with weather APIs and soil sensors for proactive disease alerts based on environmental conditions.

Improved Model: Fine-tuning the CNN model to detect severity levels and use transfer learning for broader crop coverage.

Offline Support: Fully enabling offline diagnosis capabilities using on-device ML inference (e.g., TensorFlow Lite).
