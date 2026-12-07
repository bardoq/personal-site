from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    # ---- EDIT EVERYTHING HERE ----
    profile = {
        "name": "Noiz.",                  # big name / brand
        "alias": "Elisha",                # short subtitle under the name
        "tagline": "CS Student @ OAU",    # role / bio line
        "avatar": "avatar.png",           # file inside static/img/
        "links": [
            {"title": "Github",  "icon": "fa-github",    "url": "https://github.com/bardoq"},
            {"title": "X",       "icon": "fa-x-twitter", "url": "https://x.com/ElishaErio58279"},
            {"title": "Website", "icon": "fa-globe",     "url": "https://bardoq.github.io/"},
        ],
    }
    return render_template("index.html", profile=profile)


if __name__ == "__main__":
    app.run(debug=True)
