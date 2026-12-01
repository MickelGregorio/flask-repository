"""Build the static site into docs/ for GitHub Pages:  python freeze.py"""
from flask_frozen import Freezer
from app import app

app.config.update(FREEZER_DESTINATION="docs", FREEZER_RELATIVE_URLS=True, FREEZER_REMOVE_EXTRA_FILES=True)

if __name__ == "__main__":
    Freezer(app).freeze()
    open("docs/.nojekyll", "w").close()
    print("Built docs/ — commit it and serve it with GitHub Pages (main branch, /docs folder).")
