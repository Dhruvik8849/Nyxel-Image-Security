Setup and Run

1) Create and activate virtualenv (recommended):
   python -m venv venv
   venv\Scripts\activate

2) Install dependencies:
   pip install -r requirements.txt

3) Run the Flask app:
   python app.py

4) Open http://127.0.0.1:5000 in your browser.

Notes
- Templates are in `templates/` and static files are in `static/`.
- The server saves uploads to the `uploads/` directory (auto-created). (Uploads are ignored by git via `.gitignore`.)
- For encryption upload a PNG. For decryption upload the text file produced by the encrypt step.

---

Deployment & GitHub

- Push to GitHub:
  1. git init
  2. git add .
  3. git commit -m "Initial commit"
  4. Create a remote GitHub repo and `git remote add origin <url>`
  5. git push -u origin main

- Recommended: Use a platform that supports running a WSGI server (Render, Railway, or Heroku) to serve this Flask app using `gunicorn app:app`.

Vercel notes (optional)
- Vercel is primarily for static sites and serverless functions. Deploying a Flask app on Vercel requires converting routes into Python serverless functions under an `api/` folder or using a platform that supports long-running WSGI processes (Render). If you want to deploy on Vercel I can convert the app into API functions for you.

Security & Best Practices
- Do not commit `venv/`, secret passwords, or `.env` files.
- Consider using HTTPS and verifying uploaded file types in production.


