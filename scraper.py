import os
import pandas as pd
from google_play_scraper import Sort, reviews
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def scrape_bmw_reviews(count=500):
    app_id = 'de.bmw.connected.mobile20.row'
    
    print(f"🚀 Starting data collection for App: {app_id}")
    print(f"📥 Fetching the latest {count} reviews...")
    
    try:
        raw_reviews, _ = reviews(
            app_id,
            lang='en',      
            country='de',   
            sort=Sort.NEWEST,
            count=count
        )
        
        print(f"✅ Successfully downloaded {len(raw_reviews)} total reviews from Google.")
        
        # Pure Python filtering (Bypasses the Pandas Cython checknull bug)
        processed_data = []
        for r in raw_reviews:
            score = r.get('score')
            # Only keep 1 and 2 star reviews
            if score is not None and score <= 2:
                processed_data.append({
                    'timestamp': r.get('at'),
                    'rating': score,
                    'review_text': r.get('content'),
                    'likes': r.get('thumbsUpCount', 0)
                })
        
        # Now convert our clean, pre-filtered list into a DataFrame
        negative_reviews = pd.DataFrame(processed_data)
        
        if negative_reviews.empty:
            print("⚠️ No negative reviews found in this batch.")
            return
            
        # Ensure data directory exists
        os.makedirs('data', exist_ok=True)
        
        # Save to CSV
        output_path = 'data/bmw_reviews_raw.csv'
        negative_reviews.to_csv(output_path, index=False)
        
        print(f"🚨 Isolated {len(negative_reviews)} negative feedback/bug reports.")
        print(f"💾 Raw data successfully cached at: {output_path}\n")
        
        print("--- Data Preview ---")
        print(negative_reviews[['rating', 'review_text']].head(3))
        
    except Exception as e:
        print(f"❌ Scraping pipeline failed: {e}")

if __name__ == "__main__":
    scrape_bmw_reviews(count=500)