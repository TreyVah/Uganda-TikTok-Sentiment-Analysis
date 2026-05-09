import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

def fetch_tiktok_comments(video_url):
    api_key = os.getenv("RAPIDAPI_KEY")
    
    # EXACT URL for TIKWM Scraper from your screenshot
    url = "https://tiktok-scraper7.p.rapidapi.com/comment/list"

    # The TIKWM API uses GET, but the parameters might be different
    # Most TIKWM endpoints use 'url' or 'url' + 'hd'
    querystring = {"url": video_url}

    headers = {
        "x-rapidapi-key": api_key,
        "x-rapidapi-host": "tiktok-scraper7.p.rapidapi.com"
    }

    print(f"--- Mentoring: Fetching comments for {video_url[:30]}... ---")

    try:
        response = requests.get(url, headers=headers, params=querystring)
        
        if response.status_code == 200:
            data = response.json()
            # Save raw data for your assignment records
            with open('data/raw/raw_comments.json', 'w') as f:
                json.dump(data, f)
            return data
        else:
            print(f"❌ Error {response.status_code}: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return None