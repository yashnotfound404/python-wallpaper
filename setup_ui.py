import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import requests
import os

api_key_entry = None
api_url_entry = None
save_path_entry = None
tolerance_scale = None
tolerance_var = None



def write_config(api_key: str, save_path: str, tolerance: float) -> None:
    content = (
        "# Automatically generated config file\n"
        "NASA_DAILY_API_KEY = \"%s\"\n"
        "NASA_DAILY_API_URL = \"https://api.nasa.gov/planetary/apod\"\n"
        "SAVE_PATH = \"%s\"\n"
        "TOLERANCE = %s\n"
    ) % (api_key, save_path, repr(tolerance))

    base_dir = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(base_dir, "config.py")

    with open(target, "w", encoding="utf-8") as f:
        f.write(content)


def test_api_key(api_key: str):
    url = "https://api.nasa.gov/planetary/apod"
    try:
        resp = requests.get(url, params={"api_key": api_key}, timeout=6)
    except requests.RequestException as exc:
        return False, f"Request failed: {exc}"

    if resp.status_code == 200:
        return True, None
    message = None
    try:
        data = resp.json()
    except ValueError:
        message = f"HTTP {resp.status_code}"
    else:
        error_obj = data.get("error")
        if isinstance(error_obj, dict):
            if "message" in error_obj:
                message = error_obj["message"]
        else:
            if "message" in data:
                message = data["message"]
            elif "msg" in data:
                message = data["msg"]

    return False, message


def open_folder_picker():
    global save_path_entry
    folder = filedialog.askdirectory()
    if folder and save_path_entry:
        save_path_entry.delete(0, tk.END)
        save_path_entry.insert(0, folder)


def on_save(root: tk.Tk):
    global api_key_entry, save_path_entry, tolerance_scale

    api_key = api_key_entry.get().strip() if api_key_entry else ""
    save_path = save_path_entry.get().strip() if save_path_entry else ""
    tolerance = float(tolerance_scale.get()) if tolerance_scale else 0.9

    if not api_key:
        messagebox.showerror("Validation error", "API key cannot be empty.")
        return
    if not save_path:
        messagebox.showerror("Validation error", "Save path cannot be empty.")
        return

    try:
        os.makedirs(save_path, exist_ok=True)
        write_config(api_key, save_path, tolerance)
    except Exception as exc:
        messagebox.showerror("Write error", f"Failed to write config: {exc}")
        return

    root.destroy()


def launch_setup():
    global api_key_entry, api_url_entry, save_path_entry, tolerance_scale

    root = tk.Tk()
    root.title("APOD Wallpaper Setup")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=12)
    frame.grid(row=0, column=0, sticky="nsew")

    # API key
    ttk.Label(frame, text="NASA API Key:").grid(row=0, column=0, sticky="w")
    api_key_entry = ttk.Entry(frame, width=50)
    api_key_entry.grid(row=0, column=1, columnspan=2, pady=4)
    # Helper text under the API key entry (clickable link)
    import webbrowser
    api_help = tk.Label(
        frame,
        text="Get your API key from NASA: https://api.nasa.gov/",
        fg="gray",
        cursor="hand2"
    )
    api_help.grid(row=1, column=1, columnspan=2, sticky="w")
    def _open_nasa(event=None):
        webbrowser.open("https://api.nasa.gov/")
    api_help.bind("<Button-1>", _open_nasa)

    # Save path
    ttk.Label(frame, text="Save path:").grid(row=2, column=0, sticky="w")
    save_path_entry = ttk.Entry(frame, width=42)
    save_path_entry.grid(row=2, column=1, pady=4, sticky="w")
    browse_btn = ttk.Button(frame, text="Browse...", command=open_folder_picker)
    browse_btn.grid(row=2, column=2, padx=6)

    # Tolerance

    ttk.Label(frame, text="Tolerance:").grid(row=3, column=0, sticky="w")
    tolerance_var = tk.DoubleVar(value=0.9)
    tolerance_scale = ttk.Scale(frame, from_=0.7, to=1.0, orient=tk.HORIZONTAL, variable=tolerance_var)
    tolerance_scale.grid(row=3, column=1, sticky="ew", pady=6)

    # Current tolerance percentage label (right of slider)
    tol_pct_label = ttk.Label(frame, text=f"{int(tolerance_var.get()*100)}%")
    tol_pct_label.grid(row=3, column=2, sticky="w", padx=(8,0))

    def _on_tolerance_change(val):
        try:
            v = float(val)
        except Exception:
            v = tolerance_var.get()
        tol_pct_label.config(text=f"{int(v*100)}%")

    # Attach scale movement to update label
    tolerance_scale.config(command=_on_tolerance_change)

    # Recommended text below the slider
    rec_label = ttk.Label(frame, text="Recommended Tolerance : 85%")
    rec_label.grid(row=4, column=1, columnspan=2, sticky="w", pady=(2,8))

    # Buttons
    def on_test():
        key = api_key_entry.get().strip()
        if not key:
            messagebox.showwarning("No API key", "Please enter an API key first.")
            return
        ok, err = test_api_key(key)
        if ok:
            messagebox.showinfo("API key OK", "API key validated successfully.")
        else:
            messagebox.showerror("API key failed", f"Validation failed: {err}")

    test_btn = ttk.Button(frame, text="Test API Key", command=on_test)
    test_btn.grid(row=5, column=0, pady=8)

    save_btn = ttk.Button(frame, text="Save & Continue", command=lambda: on_save(root))
    save_btn.grid(row=5, column=2, pady=8)

    # Layout tweaks
    for i in range(3):
        frame.grid_columnconfigure(i, weight=1)

    root.mainloop()

    