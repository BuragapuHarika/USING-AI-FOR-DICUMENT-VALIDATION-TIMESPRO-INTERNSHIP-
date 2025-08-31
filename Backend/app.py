# from flask import Flask, request, jsonify, send_file
# from flask_cors import CORS
# import os
# import pandas as pd
# from utils.resume_processor import validate_resumes
# from utils.image_processor import validate_images

# app = Flask(__name__)
# CORS(app)

# @app.route('/')
# def home():
#     return '✅ Flask backend is running!'

# @app.route('/validate-resumes', methods=['POST'])
# def resume_route():
#     data = request.get_json()
#     base_path = data.get('base_path')
#     output_dir = data.get('output_dir')

#     if not os.path.isdir(base_path):
#         return jsonify({"error": "Invalid resume path"}), 400

#     if not os.path.exists(output_dir):
#         os.makedirs(output_dir)

#     df = validate_resumes(base_path)
#     output_file = os.path.join(output_dir, "resumes_validated.xlsx")
#     df.to_excel(output_file, index=False)

#     return jsonify({"excel": output_file})


# @app.route('/validate-images', methods=['POST'])
# def image_route():
#     data = request.get_json()
#     base_path_train = data.get('base_path_train')
#     base_path_test = data.get('base_path_test')
#     output_dir = data.get('output_dir')

#     if not os.path.isdir(base_path_train) or not os.path.isdir(base_path_test):
#         return jsonify({"error": "Invalid image dataset paths"}), 400

#     if not os.path.exists(output_dir):
#         os.makedirs(output_dir)

#     df = validate_images(base_path_train, base_path_test)
#     output_file = os.path.join(output_dir, "images_validated.xlsx")
#     df.to_excel(output_file, index=False)

#     return jsonify({"excel": output_file})


# @app.route('/download/<filename>', methods=['GET'])
# def download_file(filename):
#     # ✅ Try matching actual output dir (from POST request)
#     # Since you are writing to: C:\Users\harik\OneDrive\Desktop\PYTHON\Backend\csv_output
#     # Let’s use that same full path here
#     output_dir = os.path.join("C:\\Users\\harik\\OneDrive\\Desktop\\PYTHON\\Backend\\csv_output")
#     file_path = os.path.join(output_dir, filename)

#     if os.path.exists(file_path):
#         return send_file(file_path, as_attachment=True)
#     else:
#         return jsonify({"error": f"File not found: {file_path}"}), 404


# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import pandas as pd
from utils.resume_processor import validate_resumes
from utils.image_processor import validate_images

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return '✅ Flask backend is running!'

@app.route('/validate-resumes', methods=['POST'])
def resume_route():
    data = request.get_json()
    base_path = data.get('base_path')
    output_dir = data.get('output_dir')

    if not os.path.isdir(base_path):
        return jsonify({"error": "Invalid resume path"}), 400

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    df = validate_resumes(base_path)
    output_file = os.path.join(output_dir, "resumes_validated.xlsx")
    df.to_excel(output_file, index=False)

    return jsonify({"excel": output_file})


@app.route('/validate-images', methods=['POST'])
def image_route():
    data = request.get_json()
    base_path_train = data.get('base_path_train')
    base_path_test = data.get('base_path_test')
    output_dir = data.get('output_dir')

    if not os.path.isdir(base_path_train) or not os.path.isdir(base_path_test):
        return jsonify({"error": "Invalid image dataset paths"}), 400

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    df = validate_images(base_path_train, base_path_test)
    output_file = os.path.join(output_dir, "images_validated.xlsx")
    df.to_excel(output_file, index=False)

    image_data = df.to_dict(orient='records')

    return jsonify({"excel": output_file, "images": image_data})


@app.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    output_dir = os.path.join("C:\\Users\\harik\\OneDrive\\Desktop\\PYTHON\\Backend\\csv_output")
    file_path = os.path.join(output_dir, filename)

    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return jsonify({"error": f"File not found: {file_path}"}), 404


@app.route('/images/<dataset>/<filename>')
def serve_image(dataset, filename):
    if dataset == 'training':
        folder = "C:\\Users\\harik\\OneDrive\\Desktop\\PYTHON\\Backend\\dataset\\dataset\\training_data\\images"
    elif dataset == 'testing':
        folder = "C:\\Users\\harik\\OneDrive\\Desktop\\PYTHON\\Backend\\dataset\\dataset\\testing_data\\images"
    else:
        return jsonify({"error": "Invalid dataset"}), 400

    file_path = os.path.join(folder, filename)
    if os.path.exists(file_path):
        return send_file(file_path, mimetype='image/jpeg')
    else:
        return jsonify({"error": "Image not found"}), 404


if __name__ == '__main__':
    app.run(debug=True, port=5000)

