# Face Filters

A real-time webcam face filter app built with OpenCV and Pillow. Detects your face, eyes, and mouth, then overlays one of several image filters (hats, glasses, hearts, and more) that track your position, size, and head tilt.

## How it works

- Haar cascade classifiers (bundled with OpenCV) detect the face, eyes, and mouth in each webcam frame.
- The distance and angle between detected eyes are used to scale and rotate the filter image to match head tilt.
- Detected mouth movement (smile) is used to trigger extra effects on some filters (e.g. the Lebron filter brightens when you smile).
- Press **E** to cycle through the available filters live.
- Press **Q** to quit.

## Filters included

| Filter | Trigger |
| --- | --- |
| None (default) | starting filter |
| Faker | cycle with `E` |
| Olivia | cycle with `E` |
| Mario hat | cycle with `E` |
| Glasses | cycle with `E` |
| Lebron (brightens on smile) | cycle with `E` |
| Heart eyes | cycle with `E` |

## Requirements

- Python 3.9+
- A webcam

## Setup

```bash
pip install -r requirements.txt
python main.py
```

> **Note:** the `keyboard` library requires the script to run with administrator/root privileges on some platforms in order to detect key presses globally.

## Project structure

```
face-filters/
├── main.py       # main application loop
├── images/        # filter overlay images
└── requirements.txt
```

## Controls

- `E` — cycle to the next filter
- `Q` — quit the app

## License

MIT — see [LICENSE](LICENSE).
