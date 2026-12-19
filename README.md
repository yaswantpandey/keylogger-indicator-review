# Keylogger Indicator Review

Correlate keyboard-monitoring and process behavior events in an exported CSV file.

## Quick start

Use Python 3.12 or later. This project uses only the Python standard library. These examples use the Windows Python launcher. On Linux and macOS, replace `py` with `python3`.

```powershell
git clone https://github.com/yaswantpandey/keylogger-indicator-review.git
cd keylogger-indicator-review
py main.py
py main.py events.csv
```

The bundled [events.csv](events.csv) uses `process_id,name,event`. Assign a unique ID to each process instance. The report groups observations by ID and name, and lists the relevant indicators.

## Working with the results

`keyboard_hook`, `raw_keyboard` and `key_polling` trigger review. Context such as `startup_entry`, `hidden_window`, `outbound_connection` or `unsigned_binary` raises priority. Accessibility tools can produce similar results. This utility reads exports and never captures keystrokes.

## Tests

Run the tests from the repository root.

```powershell
py -B -m unittest discover -v
```
