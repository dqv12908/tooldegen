from pytrends.request import TrendReq
import pandas as pd
from datetime import datetime, timedelta

def get_trending_searches():
    try:
        # Initialize pytrends
        pytrends = TrendReq(hl='en-US', tz=360)
        
        # Get real-time trending searches
        trending_searches = pytrends.trending_searches(pn='united_states')
        
        # Get the top 5 searches
        top_searches = trending_searches.head(5)
        
        # Get current time
        current_time = datetime.now()
        four_hours_ago = current_time - timedelta(hours=4)
        
        print(f"\nTop 5 Trending Searches (Last 4 Hours - Updated at {current_time.strftime('%Y-%m-%d %H:%M:%S')})")
        print("----------------------------------------")
        
        # Display results
        for idx, search in enumerate(top_searches, 1):
            print(f"\n{idx}. {search}")
            
            # Get related queries for each trending search
            try:
                pytrends.build_payload([search], timeframe='now 4-H')
                related_queries = pytrends.related_queries()
                
                if related_queries[search]['top'] is not None:
                    top_related = related_queries[search]['top'].iloc[0]['query']
                    print(f"   Related Query: {top_related}")
            except Exception as e:
                print("   Unable to fetch related queries")
        
    except Exception as e:
        print(f"Error fetching trending searches: {str(e)}")

if __name__ == "__main__":
    get_trending_searches() 