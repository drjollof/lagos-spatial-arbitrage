import pandas as pd
import numpy as np
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

def main():
    df = pd.read_csv('lagos_flat_dataset.csv')
    unique_locations = df['Location_Text'].dropna().unique()
    print(f"Starting geocoding process for {len(unique_locations)} unique locations...")

    # Initialize Geocoder
    geolocator = Nominatim(user_agent="lagos_financial_engineer_model", timeout=10)
    geocode = RateLimiter(
        geolocator.geocode, 
        min_delay_seconds=2, 
        max_retries=3, 
        error_wait_seconds=5
    )

    location_coords = {}

    # Geocode unique locations
    for loc in unique_locations:
        search_query = f"{loc}, Nigeria" 
        
        try:
            location_data = geocode(search_query)
            if location_data:
                location_coords[loc] = (location_data.latitude, location_data.longitude)
            else:
                # Fallback to broader search
                broader_query = ", ".join(loc.split(',')[-2:]).strip() + ", Nigeria"
                location_data_broad = geocode(broader_query)
                
                if location_data_broad:
                    location_coords[loc] = (location_data_broad.latitude, location_data_broad.longitude)
                else:
                    location_coords[loc] = (None, None)
                    
        except Exception as e:
            print(f"Skipping {loc} due to error: {e}")
            location_coords[loc] = (None, None)

    # Map coordinates back to the main DataFrame
    df['Latitude'] = df['Location_Text'].map(lambda x: location_coords.get(x, (None, None))[0])
    df['Longitude'] = df['Location_Text'].map(lambda x: location_coords.get(x, (None, None))[1])

    # Drop properties that couldn't be geocoded
    df = df.dropna(subset=['Latitude', 'Longitude'])

    
    print("Applying targeted spatial jittering to coincident points...")
    
    # Identify overlapping coordinates
    duplicates_mask = df.duplicated(subset=['Latitude', 'Longitude'], keep='first')
    
    # Apply noise (~20 meters) ONLY to overlapping coordinates
    jitter_amount = 0.0002 
    df.loc[duplicates_mask, 'Latitude'] += np.random.normal(0, jitter_amount, size=duplicates_mask.sum())
    df.loc[duplicates_mask, 'Longitude'] += np.random.normal(0, jitter_amount, size=duplicates_mask.sum())

    # Save the final dataset
    df.to_csv('lagos_property_dataset.csv', index=False)
    print(f"Saved dataset with {len(df)} records.")

if __name__ == "__main__":
    main()