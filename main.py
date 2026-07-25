from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from bs4 import BeautifulSoup
import httpx
import time

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/audit")
async def audit_url(url: str):
    # Ensure URL has a scheme
    if not url.startswith("http"):
        url = "https://" + url
        
    start_time = time.time()
    
    # Fetch the webpage asynchronously
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, timeout=10.0, follow_redirects=True)
    except httpx.RequestError:
        raise HTTPException(status_code=400, detail="Invalid URL or connection timeout.")
        
    response_time = round((time.time() - start_time) * 1000, 2)
    
    # Ensure it's an HTML page
    if "text/html" not in response.headers.get("content-type", "").lower():
        raise HTTPException(status_code=400, detail="URL does not point to a valid HTML page.")
        
    # Parse HTML with BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Extract metrics
    title = soup.title.string.strip() if soup.title and soup.title.string else None
    
    meta_tag = soup.find('meta', attrs={'name': 'description'})
    meta_desc = meta_tag.get('content', '').strip() if meta_tag else None
        
    h1_count = len(soup.find_all('h1'))
    
    images = soup.find_all('img')
    images_missing_alt = sum(1 for img in images if not img.get('alt'))
    
    text_content = soup.get_text(separator=' ')
    word_count = len(text_content.split())
    
    return {
        "status_code": response.status_code,
        "response_time_ms": response_time,
        "title": title,
        "meta_description": meta_desc,
        "h1_count": h1_count,
        "images_missing_alt": images_missing_alt,
        "word_count": word_count
    }

# Mount the static folder to serve the frontend
app.mount("/", StaticFiles(directory="static", html=True), name="static")