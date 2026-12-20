# User Profile Card Generator

## Description
A web application that creates user profile cards
using Python Flask, HTML, CSS and JavaScript.

## Features
- User name, bio and image URL form
- Flask POST API
- JSON request and response
- Server-side input validation
- 400 error handling
- Safe text rendering
- Styled profile card

## Requirements
- Python 3
- Flask

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies.

```bash
pip install -r requirements.txt
```

## Run the application

```bash
python app.py
```

Open http://127.0.0.1:5000

## API Endpoint

POST /profile

Content-Type: application/json

Example request:

```json
{
  "name": "John",
  "bio": "Learning Python",
  "image_url": "https://example.com/image.jpg"
}
```