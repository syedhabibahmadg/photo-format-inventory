# Photo Format Inventory

Count files and bytes by photo format before importing a folder into a photo library. The CLI inspects the immediate directory using file extensions and sizes. It leaves files untouched and omits filenames from the JSON report.

Clone the repository and run with Python 3.10 or later. No dependencies are required.

    python -B photo_inventory.py .

An empty directory or one with no supported photo extensions returns an empty JSON object. JPEG, PNG, WebP, HEIC, TIFF and DNG are supported. Run the tests with `python -B -m unittest -v`.
