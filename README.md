# Taiwan Power Monitor Agent (台灣電力小幫手)

![Taipower](https://www.taipower.com.tw/images/logo.png)

A Google ADK Agent that monitors Taiwan's real-time power consumption, operating reserves, and generation mix (Nuclear, Coal, Solar, Wind) using Taipower Open Data.

這是一個 Google ADK Agent，利用台電開放資料來監控台灣即時用電量、備轉容量率以及發電結構（核能、燃煤、太陽能、風力等）。

## Features (功能)
- **Real-time Load**: Check current MW usage and reserve %. (即時負載與備轉容量)
- **Status Lights**: Understand "Green/Yellow/Red" power alerts. (供電燈號說明)
- **Energy Mix**: See the breakdown of power sources. (發電結構分析)

## Prerequisites (事前準備)
- Python 3.11+
- Google Gemini API Key (`GOOGLE_API_KEY`)
- Docker (Optional)

## Setup (安裝設定)

1. **Clone & Enter Directory**:
   ```bash
   git clone https://github.com/<your-username>/adk-tw-power.git
   cd adk-tw-power
   ```

2. **Environment Variables**:
   Create `.env`:
   ```bash
   GOOGLE_API_KEY=your_api_key_here
   MODEL_NAME=gemini-2.0-flash-exp
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage (使用方式)

### Local Development (本地開發)
Run the ADK Web UI with hot-reload:
```bash
make dev
# or
adk web tw_power
```
Open http://localhost:8000 to chat.

### Docker (容器化執行)
Build and run the container:
```bash
make build
make run
```

## Tools (工具)
- `get_power_status`: Fetches load and reserve margin.
- `get_generation_mix`: Fetches generation breakdown.
- `explain_light_color`: Explains supply status codes.

## Data Source (資料來源)
- [Taipower Open Data (台灣電力公司開放資料)](https://www.taipower.com.tw)
