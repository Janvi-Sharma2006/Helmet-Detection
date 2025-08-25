# from ultralytics import YOLO

# # Define the absolute path to the dataset YAML file
# dataset_path = "C:/Users/Jitashi Arora/Downloads/Helmet Detection YOLOv8.v1i.yolov8/data.yaml"

# # Load YOLOv8 model from scratch
# model = YOLO("yolov8n.yaml")  # This loads YOLOv8 nano architecture for training

# # Train the model
# model.train(
#     data=dataset_path,  # Path to dataset
#     epochs=50,         # Increase epochs for better accuracy
#     imgsz=640,         # Image size
#     batch=8,           # Adjust batch size (reduce if memory issue)
#     workers=4,         # Number of CPU workers
#     device="cpu"       # Change to 'cuda' if using GPU
# )

# # Save the trained model
# model.export(format="torchscript")  # Saves as 'yolov8n.torchscript'

# print("Training complete. Model saved successfully.")



from flask import Flask, render_template, request, redirect, url_for, send_from_directory, jsonify
import os
from ultralytics import YOLO
import cv2
import torch
import time

app = Flask(__name__, static_folder='static', template_folder='templates')

UPLOAD_FOLDER = 'static/uploads'
RESULT_FOLDER = 'static/results' 
MODEL_PATH = "runs/detect/train3/weights/best.pt"

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['RESULT_FOLDER'] = RESULT_FOLDER

model = YOLO(MODEL_PATH)

@app.route('/')
@app.route('/home')
def home():
    return render_template('index.html', title="Home - HelmTrack")

@app.route('/blog')
def blog():
    return render_template('blog.html', title="Blog - HelmTrack")

@app.route('/about')
def about():
    return render_template('about.html', title="About - HelmTrack")

@app.route('/review')
def review():
    return render_template('review.html', title="Reviews - HelmTrack")

@app.route('/helmet')
def helmet():
    return render_template('helmet.html', title="Helmet Detection - HelmTrack")

@app.route('/upload', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file:
        filename = f"{int(time.time())}_{file.filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        results = model.predict(filepath, save=True, project=app.config['RESULT_FOLDER'], name='predict', exist_ok=True)

        output_folder = os.path.join(app.config['RESULT_FOLDER'], 'predict')
        result_files = sorted(os.listdir(output_folder), key=lambda x: os.path.getctime(os.path.join(output_folder, x)), reverse=True)

        detected_image = None
        for file in result_files:
            if file.startswith(os.path.splitext(filename)[0]): 
                detected_image = file
                break

        if not detected_image:
            return jsonify({"error": "Result image not found"}), 500

        return jsonify({
            "uploaded_image": url_for('static', filename=f'uploads/{filename}'),
            "result_image": url_for('static', filename=f'results/predict/{detected_image}')
        })

@app.route('/static/uploads/<filename>')
def get_uploaded_image(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/static/results/predict/<filename>')
def get_result_image(filename):
    return send_from_directory(os.path.join(app.config['RESULT_FOLDER'], 'predict'), filename)

if __name__ == '__main__':
    app.run(debug=True)