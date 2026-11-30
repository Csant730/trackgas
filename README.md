TrackGas helps you compare Chicago gas prices by ZIP code, find the cheapest reported station, and estimate your fill up cost. It also shows weekly Chicago price history and a next week forecast.
# TrackGas

**COMP 150 Final Project**  
**Team:** Carlos Santizo and Sharlene Manuel Cano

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


## AI usage disclosure

We used ChatGPT as a learning and coding aid while building TrackGas. It
helped us understand how Python serves a website, how to choose and
connect to the Google Places API, and how to use pandas to organize and
sort station results in our Colab prototype. It also helped us draft and
debug parts of the code and showed us how to turn the prototype into a
hosted, installable web app. We learned how the pieces fit together by
running the code, troubleshooting errors, and testing ZIP code searches
in the live app.


## Team Contributions 

Carlos Santizo: I led the technical setup and deployment. I configured Google Places, tested ZIP-code searches in Colab, got TrackGas running on Windows, and deployed it through GitHub and Render. I also packaged it for the Microsoft Store and worked through the submission.

Sharlene Manuel Cano
I tested different Chicago ZIP codes and gallon amounts and checked that TrackGas showed the cheapest reported station and calculated the fill-up cost correctly, I prepared the slides explaining the problem and data sources, picked a ZIP code for the live demo, and rehearsed my part with Carlos, and I helped write the README and explained the difference between ZIP-level station prices and the Chicago-wide forecast.

## Extra Credit

- Live hosting (25 points): TrackGas is deployed on Render and can be accessed without signing in. [Open TrackGas](https://trackgas.onrender.com/)

- Live backend service (100 points): The dashboard calls our Python /api/prices endpoint on Render. It fetches reported station prices from Google Places, filters for regular unleaded in the selected ZIP code, and returns the results sorted by price.

- Microsoft Store release (100 points): TrackGas is published as an installable Windows app. Our instructor confirmed that the Microsoft Store qualifies for the app-store extra credit.[View Microsoft Store listing](https://apps.microsoft.com/detail/9NL9THK1HB3W)

- Professional GitHub repository (50 points): Our public repository includes the application source code, original notebook, dependency requirements, README, setup instructions, license, and application screenshots. 

Total extra credit requested: 275 points.

## Live Backend API Evidence

- Live API endpoint: https://trackgas.onrender.com/api/prices?zip=60617

The screenshots below demonstrate our hosted Python backend successfully processing a ZIP code request and returning structured gas station pricing data.

- Successful HTTP Request (200 OK)

<img width="1071" height="167" alt="Screenshot 2026-11-30 173338" src="https://github.com/user-attachments/assets/537db8fd-3f40-43ca-81d0-3083c18f2714" />


- JSON Response with Gas Station Data

<img width="1028" height="522" alt="Screenshot 2026-11-30 173349" src="https://github.com/user-attachments/assets/52db2d0b-7359-4d15-9230-d2ec19cdf05d" />


The API returns station names, addresses, gas prices, and reporting timestamps.

## app screenshots:
<img width="2560" height="1392" alt="Screenshot 2026-11-30 171522" src="https://github.com/user-attachments/assets/2a26a7b3-814a-4ae4-bc2a-bde0e905b8ba" />
<img width="222" height="548" alt="Screenshot 2026-11-30 171605" src="https://github.com/user-attachments/assets/6c7bea0e-4ed4-433d-82a0-3231cfabdd15" />
<img width="2560" height="1392" alt="Screenshot 2026-11-30 171541" src="https://github.com/user-attachments/assets/7546aae6-6d54-433a-81f2-0d0c53864c41" />



## website screenshots:
<img width="1920" height="1032" alt="Screenshot 2026-11-30 171736" src="https://github.com/user-attachments/assets/79cd43a1-7c11-4451-808d-dda16f8b17f0" />
<img width="1920" height="1032" alt="Screenshot 2026-11-30 171757" src="https://github.com/user-attachments/assets/75acb528-4657-41a0-8dc2-863501cefd80" />
<img width="1920" height="1032" alt="Screenshot 2026-11-30 171741" src="https://github.com/user-attachments/assets/1ea7c0d6-e478-4b63-8a0f-04fc5a537317" />

