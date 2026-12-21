from urllib.parse import urlparse

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

MAX_NAME_LEN = 50
MAX_BIO_LEN = 200


def validate(data):
    """Return (clean_data, errors). errors maps field name -> message."""
    errors = {}
    if not isinstance(data, dict):
        return None, {"_form": "Request body must be a JSON object."}

    def get_str(key):
        value = data.get(key, "")
        return value.strip() if isinstance(value, str) else ""

    name = get_str("name")
    bio = get_str("bio")
    image_url = get_str("image_url")

    if not name:
        errors["name"] = "Name is required."
    elif len(name) > MAX_NAME_LEN:
        errors["name"] = f"Name must be at most {MAX_NAME_LEN} characters."

    if not bio:
        errors["bio"] = "Bio is required."
    elif len(bio) > MAX_BIO_LEN:
        errors["bio"] = f"Bio must be at most {MAX_BIO_LEN} characters (you entered {len(bio)})."

    if not image_url:
        errors["image_url"] = "Image URL is required."
    elif not image_url.startswith("https://"):
        errors["image_url"] = "Image URL must start with https://."
    elif not urlparse(image_url).netloc:
        errors["image_url"] = "Image URL must include a host, e.g. https://example.com/me.png."

    if errors:
        return None, errors
    return {"name": name, "bio": bio, "image_url": image_url}, {}


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/profile")
def profile():
    data = request.get_json(silent=True)
    clean, errors = validate(data)
    if errors:
        message = " ".join(errors.values())
        return jsonify({"error": message, "errors": errors}), 400
    # Data is returned as-is (plain strings); the client renders it with textContent.
    return jsonify({"profile": clean}), 200


if __name__ == "__main__":
    app.run(debug=True)
