from flask import Flask, render_template, request
import os
from mean_filter import apply_mean_filter

app = Flask(__name__)

# Folder to store uploaded images
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create folder if it does not exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        file = request.files["image"]

        if file:

            filename = file.filename

            input_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            output_path = os.path.join(app.config["UPLOAD_FOLDER"], "output.png")

            # Save uploaded image
            file.save(input_path)

            # Apply mean filter
            apply_mean_filter(input_path, output_path)

            return render_template(
                "index.html",
                input_image=filename
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run()