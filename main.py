from flask import Flask   , render_template , request  
import data_search
import python_script
import json
with open("quran.json" , "r") as QURAN:
    quran  =json.load(QURAN)
app = Flask(__name__)
@app.route("/" , methods = ["GET","POST"])
def home():
    if request.method == "POST":
        text = request.form.get("text")
        data = data_search.search(text , quran)
        # data = None if data == "Not found" else data
        print(data)
        return render_template("index.html" , content = data)
    return render_template("index.html")
@app.route("/recording")
def record():
    recorded = python_script.main()
    return str(recorded)
if __name__ == "__main__":
    app.run(debug=True  , host="0.0.0.0")