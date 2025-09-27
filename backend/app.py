import os
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
STORAGE_FOLDER = os.path.join(os.path.dirname(BACKEND_DIR), "storage")
os.makedirs(STORAGE_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error":"Nenhum arquivo enviado"}),400
    
    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error":"Nome do arquivo vazio"}),400
    
    file_path = os.path.join(STORAGE_FOLDER, file.filename)
    file.save(file_path)
    
    return jsonify({"message": f"Arquivo '{file.filename}' salvo com sucesso!"}), 201

@app.route("/files", methods=["GET"])
def get_all_files():
    files= os.listdir(STORAGE_FOLDER)
    if not files:
        return jsonify({"error": "Nenhum arquivo encontrado"}),404
    return jsonify(files),200

@app.route("/files/<filename>", methods=["GET"])
def download_file(filename):
    if filename not in os.listdir(STORAGE_FOLDER):
        return jsonify({"error": " Arquivo não encontrado"}),404
    return send_from_directory(STORAGE_FOLDER, filename, as_attachment=True)

@app.route("/files/<old_name>", methods=["PUT"])
def rename_file(old_name):
    data = request.json
    new_name = data.get("new_name")

    if not new_name:
        return jsonify({"error": "Novo nome não fornecido"}), 400

    old_path = os.path.join(STORAGE_FOLDER, old_name)
    new_path = os.path.join(STORAGE_FOLDER, new_name)

    if not os.path.exists(old_path):
        return jsonify({"error": "Arquivo não encontrado"}), 404

    os.rename(old_path, new_path)

    return jsonify({"message": f"Arquivo renomeado para '{new_name}'"}), 200

@app.route("/files/<filename>", methods=["DELETE"])
def delete_file(filename):
    file_path = os.path.join(STORAGE_FOLDER, filename)

    if os.path.exists(file_path):
        os.remove(file_path)
        return jsonify({"message": f"Arquivo '{filename}' deletado com sucesso!"}), 200
    else:
        return jsonify({"error": "Arquivo não encontrado"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)


