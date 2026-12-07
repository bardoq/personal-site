# Personal Site (geekspe-style)

A one-page personal profile card built with Flask + Bootstrap + particles.js.
Recreated from the layout of https://geekspe.pythonanywhere.com/ and made
data-driven so your details live in one place.

## Files

```
personal-site/
├── app.py                      # Flask app + YOUR PROFILE DATA (edit this)
├── requirements.txt
├── templates/
│   └── index.html              # page markup
└── static/
    ├── css/main.css            # styling
    ├── js/main.js              # tooltips + particle background
    ├── js/particlesjs.json     # particle animation config
    └── img/
        ├── avatar.png          # your photo (square works best)
        └── avatar.ico          # favicon
```

## Edit your details

Open `app.py` and change the `profile` dictionary:

```python
profile = {
    "name": "Your Name",
    "alias": "you",
    "tagline": "Student @ Your School",
    "avatar": "avatar.png",
    "links": [
        {"title": "Github", "icon": "fa-github", "url": "https://github.com/yourhandle"},
        ...
    ],
}
```

Icons use Font Awesome 6 names (`fa-github`, `fa-x-twitter`, `fa-discord`,
`fa-instagram`, `fa-linkedin`, `fa-envelope`, `fa-globe`, ...).

Replace `static/img/avatar.png` with your own square photo. Replace
`static/img/avatar.ico` to change the browser-tab icon.

## Run locally

```powershell
cd personal-site
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000

## Deploy to PythonAnywhere

1. Upload the folder, create a virtualenv and `pip install -r requirements.txt`.
2. In the Web tab, set the source to `/home/<user>/personal-site` and the WSGI
   file to import `app` from `app.py` (add the folder to `sys.path`).
3. Reload the web app.

## Notes

- Layout, colors and animation are copied from the original site; only the
  content is templated.
- `particlesjs.json` is loaded from an absolute `/static/...` path, which is
  correct when the site is served at the domain root.
