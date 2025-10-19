# 🍊 Orange Rot Detection using YOLOv5n
This project detects and classifies oranges as **Healthy** or **Rot** using YOLOv5n.

## 🧠 Tools
- YOLOv5n
- Google Colab (T4 GPU)
- Label Studio
- OpenCV
- PyTorch

## 🚀 How to Run
1. Install dependencies  
   ```bash
   pip install -r scripts/requirements.txt


Run detection

python scripts/yolo_detect.py --weights weights/my_model.pt --source sample_test.mp4

📷 Results

Detects healthy and rotten oranges in images and videos.

Initialize a Git repository and push to GitHub with these commands:

git init
git add .
git commit -m "Initial commit - Orange Rot Detection using YOLOv5n"
git branch -M main
git remote add origin https://github.com/<your-username>/Orange-Rot-Detection-YOLOv5n.git
git push -u origin main
