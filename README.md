# Mint Ledger • Solana

[Open the viewer](https://graflab.github.io/mint-ledger/) · [Watch the 32-second walkthrough](https://graflab.github.io/mint-ledger/Mint-Ledger-Demo.mp4)

A reporter sees a ticker twice. Is that one mint traded in two pools, or two mints sharing a name? Open index.html locally and select Shared symbols. PINE illustrates two mints. Return to All symbols and expand DUSK for two pools that share a mint. All bundled records are invented. This standalone project began December 13, 2026.

## How CoinGecko API is used

The generator requests the first page of [Solana trending pools](https://docs.coingecko.com/v3.0.1/reference/trending-pools-network) with base_token and quote_token included. Use Python 3.10+ and set COINGECKO_DEMO_API_KEY in the process environment, then run python pools.py --demo. For Pro, use COINGECKO_PRO_API_KEY and python pools.py --fetch. Open report.html locally. The .env.example lists variable names only. Never include credentials in HTML, screenshots, commits or recordings.

Alternatively, open index.html and choose a saved JSON response from that endpoint. The browser reads the file locally without a key or network request. The displayed timestamp records report generation or import. Check source and observation dates separately. The included example.json is synthetic. No live response has been verified in this package.

## How Solana is used

The pool relationship identifies a Solana base mint. Join token metadata, ignore duplicate pool IDs and keep mint addresses case sensitive. Group by trimmed uppercased symbol and count the distinct mints inside each group. The difference between mint and symbol counts measures how much identity is lost in a symbol-only display on one page. An identical label implies no common ownership or wrongdoing. Known pool reserves exclude missing values and round to whole USD for display. Data provided by [CoinGecko](https://www.coingecko.com/en/api) for genuine API reports.

## Reproduce the checks

Run python test.py and python transport_test.py. With Node 20+ run node interface.cjs, node read-test.cjs and node demo-test.cjs. The request checks use mocks. The interface checks use a DOM double. Run python build_demo.py after editing the JavaScript or HTML template. To capture actual browser views locally, install Playwright for Python, Chromium for Playwright and ffmpeg. Run python capture.py with a fresh output directory and review the three PNGs and the MP4 before distribution. That script uses the synthetic walkthrough only.

## Browser walkthrough

These screenshots show the deployed viewer with invented records. The filter and detail controls were checked in Chrome.

### One more mint than symbol

![Eight pools, five symbols and six mints](screens/1.jpg)

### One ticker covers two mints

![Filtering to shared symbols isolates PINE](screens/2.jpg)

### Two pools can share a mint

![DUSK expands to a single mint covering both pools](screens/3.jpg)
