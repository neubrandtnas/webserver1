import json
from pathlib import Path
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
DATA_FILE = Path(__file__).resolve().parent / "bevasarlo.json"


def load_items():
  if not DATA_FILE.exists():
    return []
  with DATA_FILE.open("r", encoding="utf-8") as f:
    return json.load(f)


def save_items(items):
  with DATA_FILE.open("w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/bevasarlo", methods=["GET", "POST"])
def bevasarlolista():
  items = load_items()

  if request.method == "POST":
    nev = request.form.get("nev", "").strip()
    mennyiseg = request.form.get("mennyiseg", "").strip()
    if nev:
      next_id = max([item["id"] for item in items], default=0) + 1
      items.append(
          {"id": next_id, "nev": nev, "mennyiseg": mennyiseg or "1 db"}
      )
      save_items(items)
    return redirect(url_for("bevasarlolista"))

  return render_template("bevasarlo.html", items=items)


@app.route("/bevasarlo/szerkeszt/<int:item_id>", methods=["POST"])
def szerkeszt_item(item_id):
  items = load_items()
  uj_nev = request.form.get("nev", "").strip()
  uj_mennyiseg = request.form.get("mennyiseg", "").strip()

  for item in items:
    if item["id"] == item_id:
      if uj_nev:
        item["nev"] = uj_nev
      item["mennyiseg"] = uj_mennyiseg or item["mennyiseg"]
      break

  save_items(items)
  return redirect(url_for("bevasarlolista"))


@app.route("/bevasarlo/torol/<int:item_id>", methods=["POST"])
def torol_item(item_id):
  items = [item for item in items if item["id"] != item_id]
  save_items(items)
  return redirect(url_for("bevasarlolista"))


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)