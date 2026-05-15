import config, requests
import os
import ctypes
from screeninfo import get_monitors
from PIL import Image


def get_apod_data():
    params = {"api_key": config.NASA_DAILY_API_KEY}
    response = requests.get(config.NASA_DAILY_API_URL, params=params)
    response.raise_for_status()
    return response.json()


def download_image(url):
    os.makedirs(config.SAVE_PATH, exist_ok=True)
    filename = os.path.basename(url.split('?')[0]) or 'image'
    local_path = os.path.join(config.SAVE_PATH, filename)
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(local_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
    return local_path


def check_resolution(local):
    monitors = get_monitors()
    if monitors:
        vw, vh = monitors[0].width, monitors[0].height
    else:
        vw, vh = 1920, 1080

    TOLERANCE = 0.85

    with Image.open(local) as img:
        iw, ih = img.size

    if iw < ih:
        return False

    return iw >= vw * TOLERANCE and ih >= vh * TOLERANCE


from plyer import notification

def notify(title, message):
    notification.notify(
        title=title,
        message=message,
        timeout=5
    )


if __name__ == "__main__":
    print(config.NASA_DAILY_API_KEY)
    print(config.NASA_DAILY_API_URL)
    print(config.SAVE_PATH)
    data = get_apod_data()
    if("media_type" in data and data["media_type"] != "image"):
        notify("APOD", "Today's APOD is not an image.")
        exit(0)
    img = data["hdurl"]
    local = download_image(img)
    print(local)

    
    def set_wallpaper(path):
        path = os.path.abspath(path)
        SPI_SETDESKWALLPAPER = 20
        SPIF_UPDATEINIFILE = 0x01
        SPIF_SENDWININICHANGE = 0x02
        ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, path, SPIF_UPDATEINIFILE | SPIF_SENDWININICHANGE)
        notify("APOD", "Wallpaper updated!")

    if check_resolution(local):
        set_wallpaper(local)
        notify("APOD", "Image meets resolution requirements.")
    else:
        notify("APOD", "Image does not meet resolution requirements.")
    








