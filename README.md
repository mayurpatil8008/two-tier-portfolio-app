# Portfolio Website — Flask + MySQL

A personal portfolio website built with Python (Flask) and MySQL.

## Project Structure

```
portfolio/
├── app.py                  # Main Flask application
├── schema.sql              # Database schema + sample data
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── templates/
│   ├── base.html           # Shared layout (nav, footer)
│   ├── index.html          # Homepage (hero, skills, featured projects)
│   ├── projects.html       # All projects page
│   ├── project_detail.html # Single project page
│   └── contact.html        # Contact form
└── static/
    └── css/
        └── style.css       # All styles
```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup MySQL Database
```bash
mysql -u root -p < schema.sql
```

### 3. Configure Environment
```bash
cp .env.example .env
# Edit .env with your MySQL credentials
```

Then load `.env` in your shell or use `python-dotenv`.

### 4. Run the App
```bash
python app.py
```

Visit `http://localhost:5000`

## Pages

| Route               | Description               |
|---------------------|---------------------------|
| `/`                 | Homepage with hero, skills, featured projects |
| `/projects`         | All projects listing      |
| `/project/<id>`     | Individual project detail |
| `/contact`          | Contact form (saves to DB)|

## Customization

1. **Update your name** — search for `YourName` in `base.html` and `style.css`
2. **Add projects** — INSERT into the `projects` table in MySQL
3. **Update skills** — INSERT/UPDATE the `skills` table
4. **Read messages** — query `SELECT * FROM messages;` in MySQL
5. **Add a photo** — place it in `static/images/` and reference in `index.html`
