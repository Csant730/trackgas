from base64 import b64decode

TRACKGAS_INSTALL_FILES = {'/manifest.webmanifest': ('application/manifest+json', 'eyJpZCI6ICIvIiwgIm5hbWUiOiAiVHJhY2tHYXMiLCAic2hvcnRfbmFtZSI6ICJUcmFja0dhcyIsICJkZXNjcmlwdGlvbiI6ICJDb21wYXJlIHJlZ3VsYXIgZ2FzIHByaWNlcyBieSBDaGljYWdvIFpJUCBjb2RlLiIsICJzdGFydF91cmwiOiAiLyIsICJzY29wZSI6ICIvIiwgImRpc3BsYXkiOiAic3RhbmRhbG9uZSIsICJ0aGVtZV9jb2xvciI6ICIjMjAzZDY2IiwgImJhY2tncm91bmRfY29sb3IiOiAiI2Y1ZjdmYiIsICJpY29ucyI6IFt7InNyYyI6ICIvaWNvbi0xOTIucG5nIiwgInNpemVzIjogIjE5MngxOTIiLCAidHlwZSI6ICJpbWFnZS9wbmciLCAicHVycG9zZSI6ICJhbnkgbWFza2FibGUifSwgeyJzcmMiOiAiL2ljb24tNTEyLnBuZyIsICJzaXplcyI6ICI1MTJ4NTEyIiwgInR5cGUiOiAiaW1hZ2UvcG5nIiwgInB1cnBvc2UiOiAiYW55IG1hc2thYmxlIn1dfQ=='), '/service-worker.js': ('text/javascript', 'CnNlbGYuYWRkRXZlbnRMaXN0ZW5lcigiZmV0Y2giLCBldmVudCA9PiB7CiAgICBpZiAoZXZlbnQucmVxdWVzdC5tb2RlICE9PSAibmF2aWdhdGUiKSByZXR1cm47CiAgICBldmVudC5yZXNwb25kV2l0aChmZXRjaChldmVudC5yZXF1ZXN0KS5jYXRjaCgoKSA9PiBuZXcgUmVzcG9uc2UoCiAgICAgICAgJzwhZG9jdHlwZSBodG1sPjx0aXRsZT5UcmFja0dhcyBvZmZsaW5lPC90aXRsZT48aDE+VHJhY2tHYXMgaXMgb2ZmbGluZTwvaDE+JwogICAgICAgICsgJzxwPlJlY29ubmVjdCB0byB0aGUgaW50ZXJuZXQgYW5kIHJlbG9hZCB0byBsb29rIHVwIGdhcyBwcmljZXMuPC9wPicsCiAgICAgICAge3N0YXR1czogNTAzLCBoZWFkZXJzOiB7IkNvbnRlbnQtVHlwZSI6ICJ0ZXh0L2h0bWw7IGNoYXJzZXQ9dXRmLTgifX0KICAgICkpKTsKfSk7Cg=='), '/icon-192.png': ('image/png', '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'), '/icon-512.png': ('image/png', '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AKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBOBYfFFfmb3Pzq5v7x9nr6Ho9eV59hI4GXlgOAHYm9HPFjLAQF4C2pXpz0YOIQYSgP04dRnCgcQoArATJy0DOZwYQgD24HRlOAcV2wkAQJQAXJwrNS7EocVGAgAQJQAAUQIAECUAAFECABAlAABRAgAQJQAAUQIAECUAAFECABAlAABRAgAQJQAAUQIAECUAAFECABAlAABRAnBxdw9Ps5fAmhxabCQAAFECsAdXagznoGI7AdiJ05WBHE4MIQD7cdIyhAOJUQRgV05dNnIIMdD17f3j7DUUvb48z14CJ2P0M5wAAER5CQggSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAogQAIEoAAKIEACBKAACiBAAgSgAAov4FywAo3s1bLlMAAAAASUVORK5CYII=')}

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
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<meta name="theme-color" content="#203d66">
<script>
if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("/service-worker.js")
        .catch(error => console.warn("TrackGas install support:", error));
}
</script>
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

        if url.path in TRACKGAS_INSTALL_FILES:
            content_type, encoded = TRACKGAS_INSTALL_FILES[url.path]
            body = b64decode(encoded)
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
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
