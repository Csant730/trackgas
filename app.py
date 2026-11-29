import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

import requests

PAGE = """
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TrackGas</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; background: #f5f7fb; color: #10213c; font: 16px system-ui, sans-serif; }
  header { background: #203d66; color: white; padding: 20px 28px; }
  header strong { font-size: 27px; margin-right: 20px; }
  .layout { display: grid; grid-template-columns: 235px minmax(0, 1fr); }
  aside { background: #edf1f8; padding: 22px; min-height: calc(100vh - 76px); }
  main { padding: 22px; }
  label { display: block; font-weight: 700; margin-bottom: 6px; }
  input, button { width: 100%; padding: 11px; border-radius: 7px; font: inherit; }
  input { background: white; border: 1px solid #acbdd5; margin-bottom: 17px; }
  button { border: 0; background: #0b4bdc; color: white; font-weight: 700; cursor: pointer; }
  button:disabled { opacity: .65; cursor: wait; }
  .estimate, .card, .panel { border-radius: 12px; padding: 16px; }
  .estimate, .card { background: #e5edfc; }
  .estimate { margin-top: 20px; }
  .cards { display: grid; grid-template-columns: 1fr 1fr 1.4fr; gap: 12px; }
  .card:last-child { background: #def2e8; }
  .value { display: block; font-size: 25px; font-weight: 750; }
  .panel { margin-top: 14px; background: white; border: 1px solid #dce4f0; }
  .table-scroll { overflow-x: auto; }
  h1, h2, p { margin-top: 0; }
  h1, h2 { font-size: 18px; }
  table { border-collapse: collapse; width: 100%; text-align: left; }
  th, td { padding: 10px; border-bottom: 1px solid #e3e9f4; }
  th { background: #edf2fa; }
  tbody tr:first-child td { background: #e5f5ed; }
  a { color: #17499f; }
  #status { margin: 14px 0 0; }
  .panels { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }

  /* Stack the sidebar and results on smaller screens. */
  @media (max-width: 760px) {
    .layout, .cards, .panels { grid-template-columns: 1fr; }
    aside { min-height: 0; }
    header strong { display: block; }
  }
</style>
<header><strong>TrackGas</strong> Chicago Gas Prices by ZIP Code</header>
<div class="layout">
  <!-- Put the search inputs and cost estimates in the sidebar. -->
  <aside>
    <form id="lookup">
      <label for="zip">Chicago ZIP code</label>
      <input id="zip" value="60618" required inputmode="numeric"
             pattern="606[0-9]{2}" maxlength="5">
      <label for="gallons">Gallons</label>
      <input id="gallons" type="number" value="2" required min="0" max="9999" step="any">
      <button id="search">Find Gas Prices</button>
    </form>
    <section class="estimate" aria-live="polite">
      <h2>Estimated Cost</h2>
      At cheapest station <strong class="value" id="cheapCost">—</strong>
      At ZIP average <strong class="value" id="avgCost">—</strong>
    </section>
  </aside>
  <!-- The script fills in the summary cards, station table, and ZIP comparison. -->
  <main>
    <div class="cards">
      <div class="card">Selected ZIP<strong class="value" id="selected">—</strong></div>
      <div class="card">Average Price<strong class="value" id="average">—</strong></div>
      <div class="card">
        Cheapest Reported Station
        <strong class="value" id="cheapest">—</strong>
        <div id="address"></div>
        <a id="directions" hidden target="_blank" rel="noopener">Directions</a>
      </div>
    </div>
    <p id="status" role="status">Enter a ZIP code and click Find Gas Prices.</p>
    <section class="panel">
      <h1>Local Station Prices</h1>
      <div class="table-scroll">
        <table>
          <thead><tr><th>Station</th><th>Address</th><th>Regular / gal</th>
            <th>Reported (Chicago time)</th></tr></thead>
          <tbody id="stations"></tbody>
        </table>
      </div>
    </section>
    <div class="panels">
      <section class="panel">
        <h2>ZIP Price Comparison</h2>
        <ul id="comparison"></ul>
        <p>Search another ZIP to compare its average.</p>
      </section>
      <section class="panel">
        <h2>Gas Price Trend</h2>
        <p>History and seven-day forecast unavailable.</p>
      </section>
    </div>
  </main>
</div>
<script>
  // Set up shortcuts for finding elements and formatting prices and times.
  const el = id => document.getElementById(id);
  const money = value => new Intl.NumberFormat("en-US", {
    style: "currency", currency: "USD"
  }).format(value);
  const reportedTime = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/Chicago", dateStyle: "medium", timeStyle: "short"
  });
  const averages = new Map();
  let stations = [];

  function averagePrice() {
    return stations.reduce((total, station) => total + station.price, 0) / stations.length;
  }

  // Recalculate both estimates using the current gallons and search results.
  function updateCost() {
    const gallons = el("gallons").valueAsNumber;
    const hasCost = stations.length && Number.isFinite(gallons) && el("gallons").validity.valid;
    el("cheapCost").textContent = hasCost ? money(stations[0].price * gallons) : "—";
    el("avgCost").textContent = hasCost ? money(averagePrice() * gallons) : "—";
  }

  function render(zip) {
    // The server sorts by price, so the first station is the cheapest.
    const best = stations[0];
    el("selected").textContent = zip;
    el("average").textContent = best ? money(averagePrice()) + " / gal" : "—";
    el("cheapest").textContent = best ? best.name + " · " + money(best.price) : "—";
    el("address").textContent = best ? best.address : "";
    el("directions").hidden = !best;
    if (best) {
      el("directions").href = "https://www.google.com/maps/dir/?api=1&destination=" +
        encodeURIComponent(best.name + " " + best.address);
    }

    // Replace the old table rows and show report times in Chicago time.
    el("stations").replaceChildren();
    for (const station of stations) {
      const row = el("stations").insertRow();
      const date = new Date(station.reported);
      const time = station.reported && Number.isFinite(date.getTime())
        ? reportedTime.format(date) : "Unknown";
      for (const text of [station.name, station.address, money(station.price), time]) {
        row.insertCell().textContent = text;
      }
    }

    // Keep one average per ZIP so searches can be compared on this page.
    if (best) averages.set(zip, averagePrice());
    el("comparison").replaceChildren();
    for (const [code, avg] of averages) {
      const item = document.createElement("li");
      item.textContent = code + " · " + money(avg) + " / gal";
      el("comparison").append(item);
    }
    updateCost();
  }

  el("gallons").addEventListener("input", updateCost);

  // Ask the Python server for prices without reloading the page.
  el("lookup").addEventListener("submit", async event => {
    event.preventDefault();
    const zip = el("zip").value;
    el("search").disabled = true;
    el("status").textContent = "Looking up station prices…";
    try {
      const response = await fetch("./api/prices?zip=" + encodeURIComponent(zip));
      const data = await response.json();
      if (!response.ok) throw new Error(data.error);
      stations = data.stations;
      render(zip);
      el("status").textContent = stations.length
        ? "Google Maps · " + stations.length + " reporting stations · Regular unleaded"
        : "Google Maps returned no regular unleaded prices for this ZIP.";
    } catch (error) {
      stations = [];
      render(zip);
      el("status").textContent = error.message || "Could not retrieve prices.";
    } finally {
      el("search").disabled = false;
    }
  });
</script>
</html>
"""

def lookup_prices(zip_code, key):
    # Set up the Google Places search and list the fields we need back.
    stations = {}
    query = {
        "textQuery": f"gas stations in Chicago IL {zip_code}",
        "includedType": "gas_station",
        "strictTypeFiltering": True,
        "pageSize": 20,
    }
    headers = {
        "X-Goog-Api-Key": key,
        "X-Goog-FieldMask": (
            "nextPageToken,places.id,places.displayName,places.addressComponents,"
            "places.formattedAddress,places.fuelOptions"
        ),
    }

    # Check up to three pages of search results.
    for _ in range(3):
        response = requests.post(
            "https://places.googleapis.com/v1/places:searchText",
            headers=headers, json=query, timeout=20,
        )
        response.raise_for_status()
        page = response.json()

        # Google can return nearby stations, so check each station's actual ZIP.
        for place in page.get("places", []):
            postal_codes = {
                part.get("longText") for part in place.get("addressComponents", [])
                if "postal_code" in part.get("types", [])
            }
            if zip_code not in postal_codes:
                continue

            # Only use regular unleaded prices in US dollars.
            for fuel in place.get("fuelOptions", {}).get("fuelPrices", []):
                price = fuel.get("price", {})
                if (fuel.get("type") != "REGULAR_UNLEADED"
                        or price.get("currencyCode") != "USD"):
                    continue

                # Add the dollar and fractional parts, then use the station ID to avoid duplicates.
                amount = int(price.get("units", 0)) + price.get("nanos", 0) / 1e9
                if amount > 0:
                    stations[place["id"]] = {
                        "name": place.get("displayName", {}).get("text", "Gas station"),
                        "address": place.get("formattedAddress", ""),
                        "price": amount,
                        "reported": fuel.get("updateTime"),
                    }

        # Google sends a token when there's another page to fetch.
        token = page.get("nextPageToken")
        if not token:
            break
        query["pageToken"] = token

    return sorted(stations.values(), key=lambda station: station["price"])

class TrackGasHandler(BaseHTTPRequestHandler):
    # Use the same response headers for the webpage and the API.
    def send_body(self, status, content_type, body):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def send_json(self, status, data):
        self.send_body(status, "application/json", json.dumps(data))

    def do_GET(self):
        # Serve the page at / and handle price searches at /api/prices.
        url = urlsplit(self.path)
        if url.path == "/":
            self.send_body(200, "text/html", PAGE)
            return
        if url.path != "/api/prices":
            self.send_error(404)
            return

        # Check the ZIP on the server before calling Google Places.
        zip_code = parse_qs(url.query).get("zip", [""])[0]
        if not re.fullmatch(r"606[0-9]{2}", zip_code):
            self.send_json(400, {"error": "Enter a Chicago ZIP code beginning with 606."})
            return

        # Send the prices or an error message back to the browser as JSON.
        try:
            stations = lookup_prices(zip_code, self.server.places_key)
        except requests.HTTPError as error:
            code = error.response.status_code
            self.send_json(502, {"error": f"Google Places returned error {code}."})
            return
        except requests.RequestException:
            self.send_json(502, {"error": "Could not reach Google Places. Try again."})
            return

        self.send_json(200, {"stations": stations})

def refresh_history():
    global PAGE
    import re
    from datetime import date, timedelta
    from statistics import linear_regression

    import requests

    # This cell updates the webpage created by the main TrackGas cell.
    if "PAGE" not in globals():
        raise RuntimeError("Run the TrackGas app cell above this one first.")

    # Download the EIA's weekly gas price table for Chicago.
    eia_url = (
        "https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx"
        "?f=W&n=PET&s=EMM_EPMR_PTE_YORD_DPG"
    )
    response = requests.get(eia_url, timeout=20)
    response.raise_for_status()

    # Read the year from each table row and pair it with each price's month and day.
    weekly_prices = {}
    for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>", response.text, re.S | re.I):
        year = re.search(r"class=['\"]B6['\"][^>]*>[\s&nbsp;]*(\d{4})-", row)
        if not year:
            continue
        for month, day, price in re.findall(
            r"class=['\"]B5['\"][^>]*>\s*(\d{2})/(\d{2})[^<]*</td>\s*"
            r"<td class=['\"]B3['\"][^>]*>\s*(\d+\.\d+)",
            row,
        ):
            report_date = date(int(year[1]), int(month), int(day))
            weekly_prices[report_date] = float(price)

    # Sort oldest to newest and make sure there are enough prices for eight comparisons.
    history = sorted(weekly_prices.items())
    if len(history) < 9:
        raise ValueError("The EIA page did not return enough weekly prices.")

    # Fit a line to the last four prices and use it to estimate the price a week out.
    recent = history[-4:]
    latest_date = recent[-1][0]
    forecast_date = latest_date + timedelta(days=7)
    days = [(report_date - latest_date).days for report_date, _ in recent]
    prices = [price for _, price in recent]
    trend = linear_regression(days, prices)
    estimate = max(0, trend.intercept + trend.slope * 7)

    # Compare each of the last eight prices with the report before it.
    rows = []
    for (previous_date, previous_price), (report_date, price) in zip(
        history[-9:-1], history[-8:]
    ):
        change = round(price - previous_price, 2)
        # Show a dash when the reports are more or less than a week apart.
        if (report_date - previous_date).days != 7:
            change_text = "—"
        elif change == 0:
            change_text = "No change"
        else:
            direction = "Up" if change > 0 else "Down"
            change_text = f"{direction} ${abs(change):.2f}"

        rows.append(
            f"<tr><td>{report_date:%b %d, %Y}</td>"
            f"<td>${price:.2f}</td><td>{change_text}</td></tr>"
        )

    # Build the price history table with the newest report at the top.
    past_prices = f"""
    <section class="panel" id="trackgas-history">
      <h2>Past Prices · Chicago</h2>
      <div class="table-scroll">
        <table>
          <thead><tr><th>Week of</th><th>Regular / gal</th>
            <th>Change from prior week</th></tr></thead>
          <tbody>{"".join(reversed(rows))}</tbody>
        </table>
      </div>
      <p style="margin:10px 0 0">Source:
        <a href="{eia_url.replace('&', '&amp;')}" target="_blank" rel="noopener">
          U.S. Energy Information Administration
        </a>
      </p>
    </section>
    """

    # Build a separate card for the next week's estimate.
    forecast_card = f"""
    <div class="card" id="trackgas-forecast" style="background:#eee8fc">
      Next Week Estimate
      <strong class="value">${estimate:.2f} / gal</strong>
      <div>Chicago-wide · Week of {forecast_date:%b %d}</div>
      <small>Based on the latest four weekly prices</small>
    </div>
    """

    import json

    # Remove the previous update script if this cell is run again.
    PAGE = re.sub(
        r'<script id="trackgas-history-update">.*?</script>',
        "",
        PAGE,
        flags=re.S,
    )

    # Pass the two HTML sections to JavaScript so it can put them on the page.
    PAGE += """
    <script id="trackgas-history-update">
    (() => {
        const pastPrices = """ + json.dumps(past_prices) + """;
        const forecastCard = """ + json.dumps(forecast_card) + """;

        const main = document.querySelector("main") || document.body;
        const cards = document.querySelector(".cards");

        // Add the estimate to the top cards, or put it above the results.
        if (!document.getElementById("trackgas-forecast")) {
            if (cards) {
                cards.insertAdjacentHTML("beforeend", forecastCard);
                // Make room for the fourth card on wide screens.
                const style = document.createElement("style");
                style.textContent =
                    "@media (min-width: 1000px) {" +
                    ".cards { grid-template-columns: 1fr 1fr 1.4fr 1fr; }" +
                    "}";
                document.head.append(style);
            } else {
                main.insertAdjacentHTML("afterbegin", forecastCard);
            }
        }

        // Replace the old history or trend panel, or add the table at the bottom.
        const oldPanel = document.getElementById("trackgas-history") ||
            Array.from(main.querySelectorAll("section")).find(section =>
                /gas price trend/i.test(section.querySelector("h2")?.textContent || "")
            );

        if (oldPanel) {
            oldPanel.outerHTML = pastPrices;
        } else {
            main.insertAdjacentHTML("beforeend", pastPrices);
        }
    })();
    </script>
    """

    print("Past prices and forecast added. Refresh the TrackGas tab.")


if __name__ == "__main__":
    # Read the API key from the environment when the app starts.
    key = os.environ.get("GOOGLE_PLACES_API_KEY", "").strip()
    if not key:
        raise SystemExit("Set GOOGLE_PLACES_API_KEY before starting TrackGas.")

    # Try to load EIA history and keep going if it can't be loaded.
    try:
        refresh_history()
    except (requests.RequestException, ValueError) as error:
        print(f"Chicago price history is unavailable: {error}")

    # Start the web server using the configured host and port.
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    with ThreadingHTTPServer((host, port), TrackGasHandler) as server:
        server.places_key = key
        print(f"TrackGas is running at http://{host}:{port}", flush=True)
        server.serve_forever()
