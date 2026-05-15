# APOD Wallpaper

A small script to automatically download NASA's Astronomy Picture of the Day (APOD) and set it as your desktop wallpaper.

## 1. Overview

This repository contains `apod_wallpaper.py` and a configuration template `configExample.py`. Configure the script via `config.py` (created from the example) and run it manually or via Task Scheduler (Windows) to update your wallpaper daily.

## 2. Prerequisites

- Python 3.8+
- `apod_wallpaper.py` and `config.py` in the same folder

## 3. Configuration

### 3.1 Create `config.py` from the example

Windows (PowerShell):

```powershell
Rename-Item configExample.py config.py
```

macOS / Linux:

```bash
mv configExample.py config.py
```

### 3.2 Edit `config.py`

- Open [config.py](config.py) and set `NASA_DAILY_API_KEY` to your API key from https://api.nasa.gov/.
- Optionally set `SAVE_PATH` to the folder where images should be saved. On Windows use double backslashes `C:\\path\\to\\folder` or raw strings.
- Leave `NASA_DAILY_API_URL` as-is unless you know what you are doing.

Example `config.py`:

```python
NASA_DAILY_API_KEY = "your_api_key_here"
NASA_DAILY_API_URL = "https://api.nasa.gov/planetary/apod"
SAVE_PATH = "./images"
```

## 4. Usage

### 4.1 Manual run

Run the script manually:

```bash
python apod_wallpaper.py
```

### 4.2 Windows — Automatic daily run (Task Scheduler)

1. Find the full path to your Python executable:

```powershell
where python
```

It will print a path such as `C:\Users\username\AppData\Local\Programs\Python\Python311\python.exe`.

2. Open Task Scheduler → Create Basic Task.
3. For the task details:

- Trigger: Daily, set your preferred time (for example, 08:00).
- Action: Start a program.
- Program/script: the full path to `python.exe` (from step 1).
- Add arguments: the full path to `apod_wallpaper.py` (for example `C:\\Projects\\APOD-wallpaper\\apod_wallpaper.py`).
- Start in (optional but recommended): the folder containing your script so it can find `config.py`.

The task will run silently each day at the scheduled time.

## 5. Security notes

- Do NOT commit `config.py` to version control if it contains secret keys. Add it to `.gitignore`.
- For production, prefer using environment variables and update the script to read `os.getenv('NASA_DAILY_API_KEY')` instead of a hardcoded key.

## 6. License

ISC License

---

See [configExample.py](configExample.py) for the original template.
