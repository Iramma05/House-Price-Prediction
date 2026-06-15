from flask import Flask, render_template, request
from utils import predict_price

app = Flask(__name__)


@app.template_filter("num_format")
def num_format(value):
    return format(int(value), ",d")


@app.route("/", methods=["GET", "POST"])
def index():
    output = None
    if request.method == "POST":
        print(request.form)
        features = request.form.getlist("Features")
        print(features)
        output = predict_price(
            total_area=float(request.form.get("Total_Area")),
            location=request.form.get("location"),
            bedrooms=int(request.form.get("bedroom")),
            bathrooms=int(request.form.get("bathroom")),
            balcony="Balcony" in features,
            parking="Parking" in features,
            swimming_pool="Swimming_Pool" in features,
            garden="Garden" in features,
            air_conditioning="Air_Conditioning" in features,
            furnished="Furnished" in features,
        )

    return render_template("index.html", output=output)


if __name__ == "__main__":
    app.run(debug=True)
