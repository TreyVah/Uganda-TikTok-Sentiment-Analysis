import json
import pandas as pd
from textblob import TextBlob

def analyze_comments():
    # 1. Load the raw JSON data
    try:
        with open('data/raw/raw_comments.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: No raw data found. Run the scraper first!")
        return

    # 2. Extract the actual comments
    # TIKWM API usually stores comments under 'data' -> 'comments'
    raw_comments = data.get('data', {}).get('comments', [])
    
    if not raw_comments:
        print("No comments found in the data.")
        return

    processed_data = []

    # 3. Analyze each comment
    for item in raw_comments:
        text = item.get('text', '')
        author = item.get('author', {}).get('nickname', 'Unknown')
        
        if text:
            # Calculate Polarity (Sentiment)
            # Scale is -1.0 (Very Negative) to 1.0 (Very Positive)
            analysis = TextBlob(text)
            polarity = analysis.sentiment.polarity
            
            processed_data.append({
                "Author": author,
                "Comment": text,
                "Polarity": polarity
            })

    # 4. Create a Pandas DataFrame (as required by your assignment)
    df = pd.DataFrame(processed_data)
    
    # Save the cleaned data for the next step
    df.to_csv('data/processed/uganda_analysis.csv', index=False)
    print(f"--- Mentoring: Processed {len(df)} comments and saved to CSV ---")
    return df