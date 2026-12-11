# Shin Yoon Myint Mo Design Services (Flask website)

## Run locally
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Structure
```
app.py                  Flask app (routes + contact form handling)
templates/index.html    Page template
static/css/styles.css   Styles (colors taken from the logo)
static/js/script.js     Menu, portfolio filter, form submit
static/images/logo.png  Your logo
data/messages.csv       Contact messages (created on first submission)
```

## Customize
- Replace placeholder email, phone, and testimonials in `templates/index.html`.
- Portfolio thumbnails: in `static/css/styles.css` replace the `.t1` to `.t6` gradients with
  `background-image: url('../images/your-image.jpg');`
- For production, run with a real server, e.g. `pip install gunicorn && gunicorn app:app`,
  and turn off `debug=True`.
