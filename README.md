# Lagos Apartment Pricing: A Spatial Regression Approach

**Interactive Map:** [here](https://drjollof.github.io/lagos-apartment-pricing/)

**Main Notebook:** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/drjollof/lagos-apartment-pricing/blob/main/notebooks/gwr-modeling.ipynb)


## Overview
Standard property valuation often uses global regression models (like OLS). This project demonstrates the limitation of that approach in a diverse city like Lagos. By building a Geographically Weighted Regression (GWR) model, this project maps how localized the housing market actually is. 

## Repository Structure

```text
lagos-apartment-pricing/
├── data/
│   ├── lagos_property_dataset.csv
├── notebooks/
│   └── gwr-modeling.ipynb                
├── scripts/
│   ├── geoencoder.py                         
│   └── scraper.py           
├── index.html                                

```

## Project Workflow
1. **Data Collection:** Scraped live apartment listings across Lagos using `BeautifulSoup`.
   
2. **Geocoding:** Converted string addresses into latitude and longitude coordinates using `Geopy`.
   
3. **Data Cleaning:** Removed misclassified rental properties and outliers to focus strictly on standard residential apartment sales (1 to 5 bedrooms).
   
4. **Feature Engineering:** Addressed high multicollinearity between bedrooms, bathrooms, and toilets by creating binary variables for en-suite layouts and guest toilets.
   
5. **Spatial Adjustments:** Applied a minor spatial jitter to overlapping coordinates to prevent matrix calculation errors in the GWR model.
   
6. **Modeling:** Ran a Geographically Weighted Regression (GWR) model and compared the result with Global OLS result using the `mgwr` library.

## Key Results
* **Model Performance:** The GWR model significantly outperformed the standard OLS model, improving the Adjusted R-squared from 0.278 to 0.723 and drastically lowering the AICc. This confirms that location heavily dictates asset pricing in Lagos.
  
* **Feature Variance:** The value of adding an extra bedroom varies widely by location. The interactive map highlights areas where developers can expect the highest price premium for larger floor plans (e.g., dense commuter hubs like Shomolu).

## Tech Stack
* BeautifulSoup4, Requests, Geopy
* Pandas, NumPy
* mgwr
* GeoPandas, Folium, Seaborn, Matplotlib
```
