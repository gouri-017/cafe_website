# Cafe Directory

A simple Flask web application that allows users to explore cafe information and contribute new cafe listings through a form.

## Features

- **Cafe Directory:** Displays cafe listings stored in a CSV file.
- **Add a Cafe:** Allows users to submit new cafe details.
- **Form Validation:** Uses Flask-WTF and WTForms to validate required fields and location URLs.
- **Cafe Ratings:** Includes selectable ratings for coffee, Wi-Fi availability, and power outlets.
- **CSV Storage:** Saves submitted cafe information in `cafe-data.csv`.

## Tech Stack

- Python
- Flask
- Flask-Bootstrap
- Flask-WTF
- WTForms
- HTML / CSS
- CSV for data storage

## Project Structure

```text
Cafe-Directory/
│
├── server.py
├── cafe-data.csv
├── templates/
│   ├── index.html
│   ├── add.html
│   └── cafes.html
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone "https://github.com/gouri-017/cafe_website.git"
cd Cafe-Directory
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
```

### 5. Run the application

```bash
python server.py
```

Open `http://127.0.0.1:5000/` in your browser.

## Data Format

Cafe information is stored in `cafe-data.csv` with the following columns:

| Column | Description |
|---|---|
| Cafe Name | Name of the cafe |
| Location | Cafe location URL |
| Open | Opening time |
| Close | Closing time |
| Coffee | Coffee rating |
| Wifi | Wi-Fi rating |
| Power | Power outlet rating |

The repository includes sample cafe entries for demonstration.

## Notes

- This project uses CSV file storage instead of a relational database.
- New cafe submissions are appended to the CSV file.
- The application is intended as a small learning project demonstrating Flask routing, forms, validation, and file handling.

## Future Improvements

- Add stronger CSV handling using Python's `csv` module when writing entries.
- Improve error handling and input sanitization.
- Add search and filtering for cafe listings.
- Introduce database storage for more scalable data management.

