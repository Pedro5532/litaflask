import requests
from flask import Flask, abort
app = Flask(__name__)

try:
    domains = requests.get("https://pedro5532.github.io/lita-network/domains.json").json()["domains"]
except:
    print("Error: LitaDomain List is unreachable")
    exit()

@app.route('/')
def a():
    return "Working."

@app.route('/<litaDomain>')
def handleSite(litaDomain):
    for domain in domains:
        if domain["litaDomain"] == litaDomain:
            try:
                r = requests.get(domain["link"])
                return r.text, 200, {"Content-Type": r.headers["Content-Type"]}
            except:
                abort(502)
    abort(404)

@app.route('/<litaDomain>/<path:subpath>')
def handleSiteSubpath(litaDomain, subpath):
    for domain in domains:
        if domain["litaDomain"] == litaDomain:
            try:
                r = requests.get(domain["link"].rstrip("/") + "/" + subpath)
                return r.text, 200, {"Content-Type": r.headers["Content-Type"]}
            except:
                abort(502)
    abort(404)

if __name__ == '__main__':
    app.run(debug=True)