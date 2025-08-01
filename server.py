from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Izinkan akses dari luar (misal: Streamlit)

playlist = []

@app.route("/lagu", methods=["GET"])
def get_lagu():
    return jsonify(playlist), 200

@app.route("/lagu", methods=["POST"])
def tambah_lagu():
    data = request.get_json()
    if "judul" in data and "artis" in data:
        playlist.append(data)
        return jsonify({"message": "Lagu ditambahkan"}), 201
    return jsonify({"error": "Data tidak lengkap"}), 400

@app.route("/lagu/<int:index>", methods=["PUT"])
def ubah_lagu(index):
    data = request.get_json()
    if 0 <= index < len(playlist):
        if "judul" in data and "artis" in data:
            playlist[index] = data
            return jsonify({"message": "Lagu diubah"}), 200
        return jsonify({"error": "Data tidak lengkap"}), 400
    return jsonify({"error": "Index tidak ditemukan"}), 404

@app.route("/lagu/<int:index>", methods=["DELETE"])
def hapus_lagu(index):
    if 0 <= index < len(playlist):
        playlist.pop(index)
        return jsonify({"message": "Lagu dihapus"}), 200
    return jsonify({"error": "Index tidak ditemukan"}), 404

if __name__ == "__main__":
    app.run(debug=True)
