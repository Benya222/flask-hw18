from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)

message = [None]

tour_list = [
    {
        "name": "Романтика Парижа",
        "place": "Париж, Франція.",
        "description": "Екскурсія найкрасивішими місцями Парижа, прогулянка біля Ейфелевої вежі та круїз по річці Сені.",
        "price": "350 €",
        "date": "10.03.2027",
    },
    {
        "name": "Тропічний рай",
        "place": "Пхукет, Таїланд.",
        "description": "Відпочинок на білих пляжах, морські прогулянки, знайомство з тайською культурою та екзотичною кухнею.",
        "price": "600$",
        "date": "18.04.2027",
    },
    {
        "name": "Пригода серед гір",
        "place": "Інтерлакен, Швейцарія.",
        "description": "Подорож Швейцарськими Альпами, прогулянки гірськими стежками та відвідування мальовничих сіл.",
        "price": "450 €",
        "date": "05.06.2027",
    },
    {
        "name": "Східна казка",
        "place": "Кіото, Японія.",
        "description": "Знайомство з японськими традиціями, відвідування стародавніх храмів, гарних садів та традиційних вулиць.",
        "price": "750$",
        "date": "20.10.2027",
    },
]

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tours")
def tours():
    return render_template("tours.html", tours=tour_list, message=message[0])


@app.route("/booking/<tour_name>", methods=["GET", "POST"])
def booking(tour_name):
    if request.method == "POST":
        tour_name = request.form.get("tour-name")
        message[0] = True

        return redirect(url_for('tours'))


    return render_template("booking.html", tour_name=tour_name)


@app.route("/about")
def about():
    return render_template("about.html")


app.run(debug=True)






