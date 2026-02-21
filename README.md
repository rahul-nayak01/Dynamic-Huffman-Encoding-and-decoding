# 📘 Dynamic (Adaptive) Huffman Coding Web App

A Flask-based web application that implements **Dynamic (Adaptive) Huffman Encoding and Decoding** with real-time tree evolution visualization.

This project demonstrates how Adaptive Huffman updates the tree dynamically after each symbol without prior knowledge of frequencies.

---

## 🚀 Features

- 🔹 Dynamic Huffman Encoding
- 🔹 Dynamic Huffman Decoding
- 🔹 NYT (Not Yet Transmitted) Node Handling
- 🔹 Tree updates after every character
- 🔹 Step-by-step tree evolution diagrams
- 🔹 Encoded bitstream generation
- 🔹 Decoded output verification
- 🔹 Dockerized for deployment

---

## 🧠 Concepts Covered

- Adaptive Huffman Coding (FGK-style simplified)
- Prefix Property
- NYT Node insertion
- Binary tree traversal
- Incremental weight updates
- Real-time tree evolution

---

## 🏗 Project Structure

dynamic-huffman-app/

├── app.py  
├── Dockerfile  
├── requirements.txt  
│  
├── templates/  
│   └── index.html  
│  
└── static/  
    ├── style.css  
    └── trees/ (auto-generated tree images)

---

## ⚙️ Local Setup (Conda Recommended)

### 1️⃣ Create Environment

conda create -n dynamic_huffman_env python=3.11  
conda activate dynamic_huffman_env  

### 2️⃣ Install Dependencies

pip install -r requirements.txt  

### 3️⃣ Run Application

python app.py  

Open in browser:

http://localhost:5000  

---

## 🐳 Docker Setup

### 1️⃣ Build Image

docker build -t dynamic-huffman-app .  

### 2️⃣ Run Container

docker run -p 5000:5000 dynamic-huffman-app  

Open:

http://localhost:5000  

---

## ☁️ Push to Docker Hub

Tag image:

docker tag dynamic-huffman-app <your-dockerhub-username>/dynamic-huffman-app:latest  

Login:

docker login  

Push:

docker push <your-dockerhub-username>/dynamic-huffman-app:latest  

---

## 📊 Example Input

Text:
AADCCDD  

The system will:

- Generate adaptive encoding
- Update tree after each character
- Display tree diagrams for each stage
- Decode bitstream back to original text

---

## 📈 Output Includes

- Original Text
- Encoded Bitstream
- Decoded Text
- Tree Diagram after each character
- Dynamic weight updates

---

## 🛠 Technologies Used

- Python 3.11
- Flask
- Matplotlib
- HTML
- CSS
- Docker

---

## 📚 Theory

Dynamic Huffman Coding is a lossless compression technique where:

- No prior frequency table is required
- Tree evolves as data is processed
- Symbols are encoded based on current tree structure
- NYT node is used for unseen symbols
- Encoding and decoding remain synchronized dynamically

---

## 👨‍💻 Author

Rahul R Nayak  
AI & ML Engineering  
Data Analytics | Machine Learning | Systems  

---

## 📄 License

This project is for educational and academic purposes.


