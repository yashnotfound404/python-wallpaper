# python-wallpaper

Setup instructions for creating `config.py` from `configExample.py`.

## Configure using `configExample.py`

- Edit the example file `configExample.py` in-place and fill in your values.
- After editing, rename the file to `config.py` so the script can import it.

Rename (Windows PowerShell):

```powershell
Rename-Item configExample.py config.py
```

Rename (macOS / Linux):

```bash
mv configExample.py config.py
```

## Edit `config.py`

- Open [config.py](config.py) and set `NASA_DAILY_API_KEY` to your API key from https://api.nasa.gov/.
- Optionally set `SAVE_PATH` to the folder where images should be saved. On Windows use double backslashes `C:\\path\\to\\folder` or raw strings.
- Leave `NASA_DAILY_API_URL` as-is unless you know what you are doing.

Example `config.py` contents:

```python
NASA_DAILY_API_KEY = "your_api_key_here"
NASA_DAILY_API_URL = "https://api.nasa.gov/planetary/apod"
SAVE_PATH = "./images"
```

## Security notes

- Do NOT commit `config.py` to version control if it contains secret keys. Add it to `.gitignore`.
- Prefer using environment variables in production and modify your code to read `os.getenv('NASA_DAILY_API_KEY')` if you want to avoid storing keys on disk.

---

See [configExample.py](configExample.py) for the original template.
# python-wallpaper

Small script to set daily desktop wallpaper (e.g. NASA APOD) automatically.

Prerequisites
- Python 3.8+
- A script (apod_wallpaper.py) and a config.py in the same folder

Usage
- Run the script manually: `python apod_wallpaper.py`

Windows (recommended) — automatic daily run

If you're on Windows, the cleanest way is Task Scheduler - no extra Python libraries needed.
Steps:

1. First, find the full path to your Python executable:

	where python

	It'll give you something like C:\Users\username\AppData\Local\Programs\Python\Python311\python.exe

2. Open Task Scheduler → Create Basic Task
3. Fill in:

	- Trigger: Daily, set your preferred time (e.g. 8:00 AM)
	- Action: Start a program
	- Program: C:\...\python.exe (the path from step 1)
	- Arguments: C:\...\apod_wallpaper.py (full path to your script)
	- Start in: the folder containing your script (important — so it finds config.py)

Done - it will run silently every day in the background.


License
- ISC License
