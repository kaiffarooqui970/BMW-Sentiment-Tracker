import os
import json
import pandas as pd
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()

# Define the structure we want Gemini to enforce for EACH review
class ReviewAnalysis(BaseModel):
    feature: str = Field(description="The core app component failing. Must be one of: 'Digital Key', 'Remote Start', 'Account/Login', 'App Connectivity', 'Charging/EV Status', 'Navigation/Maps', 'Other'")
    sub_issue: str = Field(description="A concise 3-5 word summary of the exact technical bug reported.")
    severity: str = Field(description="The performance impact: 'High' (broken core utility), 'Medium' (annoying glitch), 'Low' (cosmetic/minor feature missing)")

# Define a container for the batch output
class BatchReviewAnalysis(BaseModel):
    analyses: list[ReviewAnalysis]

def analyze_bmw_feedback():
    input_file = 'data/bmw_reviews_raw.csv'
    output_file = 'data/bmw_reviews_analyzed.csv'
    
    if not os.path.exists(input_file):
        print(f"❌ Target data file not found at {input_file}. Run scraper.py first!")
        return

    # Load raw scraped dataset
    df = pd.read_csv(input_file)
    print(f"📋 Loaded {len(df)} negative reviews for processing.")
    
    # Initialize the new Google Gen AI Client (automatically looks for GEMINI_API_KEY)
    if not os.getenv("GEMINI_API_KEY"):
        print("❌ Missing GEMINI_API_KEY in your .env file!")
        return
    client = genai.Client()

    print("🧠 Engineering prompt payload and initializing Gemini model inference...")
    
    # We will format the reviews as a structured string list to send in a single high-efficiency batch
    reviews_payload = ""
    for idx, row in df.iterrows():
        reviews_payload += f"ID: {idx} | Review: {row['review_text']}\n"

    prompt = f"""
    You are an expert Senior QA and Data Analytics Lead at BMW Group. 
    Analyze the following list of bad user reviews for the My BMW mobile app. 
    For each review, classify the failing component, extract the specific bug, and assess its severity.
    Maintain strict data alignment; return exactly one analysis object per input review in the exact order presented.

    Reviews to analyze:
    {reviews_payload}
    """

    try:
        # Call Gemini 2.5 Flash with strict structured JSON output rules
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=BatchReviewAnalysis,
                temperature=0.1 # Low temperature ensures consistency and clinical classification
            ),
        )
        
        # Parse the structured JSON response string safely
        parsed_json = json.loads(response.text)
        analyses_list = parsed_json.get("analyses", [])
        
        # Build our processed analytical data columns
        analysis_df = pd.DataFrame(analyses_list)
        
        # Concatenate back with the original metadata columns (timestamp, rating, raw text, likes)
        final_df = pd.concat([df.reset_index(drop=True), analysis_df], axis=1)
        
        # Cache results safely to disk
        os.makedirs('data', exist_ok=True)
        final_df.to_csv(output_file, index=False)
        
        print(f"✅ Analysis Pipeline Completed Successfully!")
        print(f"💾 Structured dataset cached at: {output_file}\n")
        
        # Display our clean data clusters right in the terminal
        print("--- Categorization Blueprint View ---")
        print(final_df[['feature', 'sub_issue', 'severity']].head(5))

    except Exception as e:
        print(f"❌ Analysis pipeline threw an error during inference: {e}")

if __name__ == "__main__":
    analyze_bmw_feedback()