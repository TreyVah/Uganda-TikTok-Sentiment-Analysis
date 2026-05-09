from src.scraper import fetch_tiktok_comments
from src.analysis import analyze_comments
from src.visualization import generate_charts

VIDEO_URL = "https://www.tiktok.com/@solo.md/video/7633406103316860167?is_from_webapp=1&sender_device=pc"
def start_project():
    print("--- Starting Project Workflow ---")
    
    # 1. Fetch
    fetch_tiktok_comments(VIDEO_URL)
    
    # 2. Analyze
    analyze_comments()
    
    # 3. Visualize
    generate_charts()
    
    #print("\n✅ Assignment Complete! Check 'outputs/charts/' for your figures.")

if __name__ == "__main__":
    start_project()