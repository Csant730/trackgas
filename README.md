# trackgas
TrackGas helps you compare Chicago gas prices by ZIP code, find the cheapest reported station, and estimate your fill up cost. It also shows weekly Chicago price history and a next week forecast.
# TrackGas

**COMP 150 Final Project**  
**Team:** [Your full name] and [Partner’s full name]

**Live app:** [Open TrackGas](https://trackgas.onrender.com/)

## What it does and who it’s for

TrackGas helps Chicago drivers compare regular unleaded gas prices before
filling up. Drivers can enter a ZIP code to see which reporting station has
the lowest price and estimate how much a fill-up would cost there versus
at the ZIP average.

## How to use it

1. Open [TrackGas](https://trackgas.onrender.com/).
2. Enter a Chicago ZIP code, such as `60618`, and click **Find Gas Prices**.
3. Check the cheapest-station card and the station table. The table shows
   prices from lowest to highest and when each price was reported.
4. Enter the number of gallons you need to compare estimated fill-up costs.
5. Search another ZIP to compare its average. The **Past Prices** table
   and **Next Week Estimate** show Chicago-wide prices.

## Data sources and method

- **Google Places API (New)** provides station locations, reported fuel
  prices, and report times. TrackGas filters results to regular unleaded
  in the selected ZIP. It calculates the average from the stations with
  available prices and multiplies the price per gallon by the gallons entered.
  [Google Places fuel price documentation](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places#FuelPrice)
- **U.S. Energy Information Administration (EIA)** provides weekly
  Chicago-wide regular gasoline prices. TrackGas shows the change from one
  week to the next and fits a straight line to the four latest weekly
  observations to estimate the next reading.
  [EIA weekly Chicago gasoline prices](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=EMM_EPMR_PTE_YORD_DPG)

## Limits

The cheapest station is the lowest-priced station among the results that
returned a price. Some stations may be missing or have older reports.
The forecast estimates a Chicago-wide price, and we have not measured
its accuracy on held-out weeks.

## Run locally on Windows

Open PowerShell in the folder containing `app.py` and `requirements.txt`.
You’ll need Python and a Google Cloud API key with Places API (New)
enabled and billing configured.

```powershell
py -m pip install -r requirements.txt
$secret = Read-Host "Paste your Google Places API key" -AsSecureString
$env:GOOGLE_PLACES_API_KEY = [System.Net.NetworkCredential]::new("", $secret).Password
py app.py
```

Open `http://127.0.0.1:8000` in your browser. Keep PowerShell open while
you use the app. Keep your API key out of the repository.

The hosted version runs on Render. Its dashboard calls our Python
`/api/prices` endpoint when a user searches a ZIP code.
