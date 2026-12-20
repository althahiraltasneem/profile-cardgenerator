from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/profile", methods=["POST"])
def create_profile():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    name = data.get("name")
    bio = data.get("bio")
    image_url = data.get("image_url")

    # Check required fields
    if not all([name, bio, image_url]):
        return jsonify({
            "error": "All fields are required"
        }), 400

    # Check input types
    if not all(isinstance(x, str) for x in [name, bio, image_url]):
        return jsonify({"error": "Inputs must be text"}), 400

    name = name.strip()
    bio = bio.strip()
    image_url = image_url.strip()

    if not name or not bio or not image_url:
        return jsonify({"error": "Fields cannot be empty"}), 400

    # Check maximum bio length
    if len(bio) > 200:
        return jsonify({
            "error": "Bio must not exceed 200 characters"
        }), 400

    # Check HTTPS image URL
    parsed_url = urlparse(image_url)

    if parsed_url.scheme != "https" or not parsed_url.netloc:
        return jsonify({
            "error": "Image URL must start with https://"
        }), 400

    # Return profile information
    return jsonify({
        "name": name,
        "bio": bio,
        "image_url": image_url
    }), 200


if __name__ == "__main__":
    app.run(debug=True)