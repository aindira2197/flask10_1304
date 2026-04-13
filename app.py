from flask import Flask, render_template

app = Flask(__name__)

mevalar = ["Olma", "Banan", "Shaftoli", "Uzum", "Qulupnay", "Nok", "Gilos"]

@app.route('/mevalar')
def mevalar_royxati():
    filtr = [m for m in mevalar if len(m) >= 5]
    yigindi = sum(len(m) for m in filtr)

    return render_template(
        'mevalar.html',
        mevalar=filtr,
        yigindi=yigindi
    )

if __name__ == "__main__":
    app.run(debug=True)
