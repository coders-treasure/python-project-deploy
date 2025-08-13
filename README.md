# Python ML Model Deployment on AWS EC2

This repository contains a simple Flask API to serve predictions from a trained Machine Learning model.

---

## 🚀 Features
- Flask API endpoint for predictions
- `/` route to test server is running
- `/predict` route to send data and receive ML predictions
- Deployable on AWS EC2

---

## 📂 Project Structure
deploy_my_ml_project/
│-- myapp.py # Flask application
│-- model.pkl # Pre-trained ML model
│-- requirements.txt # Python dependencies
│-- README.md # Project documentation


---

## 🛠️ Local Setup (Windows / VS Code)

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>
**2.Create a virtual environment**
python -m venv venv
venv\Scripts\activate
**3.Install dependencies**
pip install -r requirements.txt
**4.Run the app**
python myapp.py

Visit http://127.0.0.1:5000 in your browser.


☁️ Deploying on AWS EC2
1.Launch EC2 Instance

OS: Ubuntu (latest LTS)

Security Group: Allow inbound rule for TCP 5000

2.SSH into EC2
ssh -i your-key.pem ubuntu@<EC2_PUBLIC_IP>

3.Install dependencies
sudo apt update
sudo apt install python3-pip python3.12-venv git -y

4.Clone the repository
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

5.Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

6.Install Python dependencies
pip install -r requirements.txt

7.Run the Flask app
python myapp.py

🌐 Access the API
Home route
http://<EC2_PUBLIC_IP>:5000/

