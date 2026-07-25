# Page Pulse
A lightweight URL auditing web tool built for the Digital Heroes SDE Internship Task.

## Setup
1. Ensure Python is installed.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the server: `python -m uvicorn main:app` 
4. Navigate to `http://localhost:8000` in your browser.
5. To run tests, execute: `python -m pytest`

## API Contract
**GET `/api/audit?url={url}`**
*   **Request:** Accepts a `url` query parameter (string).
*   **Response:** Returns a JSON object containing `status_code`, `response_time_ms`, `title`, `meta_description`, `h1_count`, `images_missing_alt`, and `word_count`.
*   **Errors:** Returns a 400 Bad Request if the URL is invalid, times out, or points to a non-HTML resource.

## Design Decisions
1. **FastAPI for the Backend:** Chosen for its native asynchronous capabilities (`async`/`await`). This prevents the server from blocking while waiting for external network requests to resolve.
2. **BeautifulSoup for Parsing:** HTML in the wild is often malformed. BeautifulSoup is highly resilient and parses broken markup safely without crashing the application.
3. **Vanilla JS Frontend:** Decoupling the frontend from a templating engine keeps the application lightweight, reduces deployment complexity, and creates a clear separation of concerns.

## AI Usage
I used AI to help scaffold the initial boilerplate for the FastAPI backend, the HTML layout, and the `pytest` structure. Afterward, I manually reviewed and refined the BeautifulSoup parsing logic to properly handle missing tags, and adjusted the error handling to ensure non-HTML responses fail gracefully and don't crash the server.