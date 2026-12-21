# User Profile Card Generator

A small Flask app. A form (name, bio, image URL) is sent as JSON via `fetch` to `POST /profile`. The server validates the data and returns JSON, and the page builds a styled profile card from that response.

## Features

- Form with **name**, **bio** and **image URL** fields
- `POST /profile` with a JSON body (sent using `fetch`)
- Server-side validation:
  - all three fields are required
  - name max 50 characters, bio max 200 characters
  - image URL must start with `https://` (and include a host)
- Invalid input returns **HTTP 400** with a JSON error message, shown next to the field
- The card is built from the **server response** using DOM APIs and `textContent`, so user text is shown as typed (a bio of `<b>hi</b>` displays literally, it is not rendered as bold)

## Project structure

```
profile-card/
├── app.py              # Flask app + validation
├── requirements.txt
├── templates/
│   └── index.html      # Form page
├── static/
│   ├── app.js          # fetch + safe card rendering
│   └── style.css
└── screenshots/        # valid.png, invalid.png
```

## Setup

```bash
git clone <your-repo-url>
cd profile-card
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## API

`POST /profile` with `Content-Type: application/json`

Request:

```json
{ "name": "Harish", "bio": "Student developer", "image_url": "https://example.com/me.png" }
```

Success (`200`):

```json
{ "profile": { "name": "Harish", "bio": "Student developer", "image_url": "https://example.com/me.png" } }
```

Invalid input (`400`):

```json
{ "error": "Image URL must start with https://.", "errors": { "image_url": "Image URL must start with https://." } }
```

## Screenshots

**Valid submission**

![Valid submission](screenshots/valid.png)

**Invalid submission** (e.g. `http://` image URL and empty name)

![Invalid submission](screenshots/invalid.png)

## Checklist

- [x] Invalid input returns a 400 error with a message
- [x] HTML typed into the form is shown as text
- [x] The card is built from the server response
