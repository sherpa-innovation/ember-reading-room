# Ember reading room

Made up for a SHERPA demo: Ember Imaging Analytics is not a real business line, and this is not real medical
software. Nothing here may be used on patients.

The reading-room library behind Ember's radiologist screens:

- `reading_room.worklist`: the studies waiting to be read, most urgent first, and claiming one to read.
- `reading_room.measurements`: distances and areas on an image, in millimetres, from its pixel spacing.
- `reading_room.report`: a report's life from draft to final, and addenda after it is final.

## Develop

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```
