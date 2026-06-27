# SOC AI IDS

A simple AI-based intrusion detection system with a Streamlit dashboard for visualizing alerts.

## Features

- Train a basic machine learning model automatically
- Run live IDS packet inspection (where supported by the environment)
- View alerts in a modern dashboard
- Log detected events to a local file

## Project Structure

```text
SOC_AI_IDS/
├── core/
│   ├── engine.py
│   ├── features.py
│   ├── logger.py
│   └── sniffer.py
├── gui/
│   └── dashboard.py
├── ml/
│   └── auto_model_builder.py
├── logs/
├── main.py
├── requirements.txt
└── tests/
```

## Requirements

- Python 3.10+
- Windows, macOS, or Linux
- Administrator privileges may be required for live packet capture on Windows

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd SOC_AI_IDS
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

### Option A: Run the main menu

```bash
python main.py
```

You will see:

```text
1 - Build Model (auto)
2 - Run IDS (Live)
3 - Dashboard
```

### Option B: Build the model only

```bash
python ml/auto_model_builder.py
```

### Option C: Run the dashboard only

```bash
streamlit run gui/dashboard.py
```

Then open:

```text
http://localhost:8501
```

## Usage Notes

- The dashboard shows recent IDS events from the log file.
- The IDS live mode uses packet capture and may require special permissions.
- If the model files are missing, the app will recreate them when needed.

## Troubleshooting

### Streamlit not found

```bash
pip install streamlit
```

### Import errors

Make sure your virtual environment is activated and dependencies were installed successfully.

### Live sniffing fails on Windows

Run the terminal as Administrator if packet capture is blocked.

## License

This project is provided as-is for educational and demonstration purposes.
