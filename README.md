# ExpenseMitra

> A Flask-based expense tracking application to help you record, organize, analyze, and manage daily expenses efficiently.

**Video Demo:** <video_link>

---

## Table of Contents

- [ExpenseMitra](#expensemitra)
  - [Table of Contents](#table-of-contents)
  - [About](#about)
  - [Features](#features)
  - [Technologies Used](#technologies-used)
  - [📸 Screenshots](#-screenshots)
  - [Function Overview](#function-overview)
    - [`index()`](#index)
    - [`add_expense()`](#add_expense)
    - [`delete()`](#delete)
    - [`download()`](#download)
  - [Validations](#validations)
    - [Accepted Categories](#accepted-categories)
  - [Analytics](#analytics)
    - [Pie Chart](#pie-chart)
    - [Bar Chart](#bar-chart)
  - [Getting Started](#getting-started)
  - [Conclusion](#conclusion)

---

## About

ExpenseMitra is a web application built with Python and Flask that demonstrates key software development concepts including database integration, form validation, data filtering, CSV exporting, data visualization, and backend development.

---

## Features

- Add expenses with descriptions, amounts, categories, and dates
- Delete individual expense records
- Categorize spending into predefined categories
- Filter expenses by date range and category
- View spending analytics through pie and bar charts
- Download full expense history as a CSV file
- Automatic total spending calculation

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend logic |
| Flask | Web framework |
| SQLite | Database storage |
| Jinja2 | HTML templating |
| HTML | Frontend structure |
| Tailwind CSS | Styling |
| CSV | Data export |

---

## 📸 Screenshots

![ExpenseMitra Dashboard](screenshots/dashboard1.png "ExpenseMitra Dashboard")
![ExpenseMitra Dashboard](screenshots/dashboard2.png "ExpenseMitra Dashboard")

## Function Overview

### `index()`
The main dashboard of the application. Handles both `GET` and `POST` requests.

- Displays all expense records and spending summaries
- Supports filtering by date and category
- Calculates expense totals
- Prepares data for pie and bar charts

### `add_expense()`
Handles adding new expenses to the database.

- Collects and validates form data (description, amount, date, category)
- Inserts valid expense records into the SQLite database
- Ensures invalid data is never stored

### `delete()`
Removes an expense record from the database.

- Receives the expense ID
- Finds and removes the matching record
- Redirects the user with a success message

### `download()`
Exports all expense data as a CSV file.

- Retrieves all expense records from the database
- Creates and writes data to a CSV file
- Sends the file to the user for download

---

## Validations

The application enforces several validations to ensure data reliability:

| Field | Rule |
|-------|------|
| **Description** | Cannot be empty |
| **Amount** | Must be a positive value (negatives and zero are rejected) |
| **Date** | Must be a valid format (validated via Python's `datetime` module) |
| **Filter Dates** | Start and end dates must both be present; end date cannot precede start date |
| **Category** | Must be one of the predefined categories |

### Accepted Categories

- Food
- Transport
- Rent
- Utilities
- Other

---

## Analytics

ExpenseMitra automatically generates spending insights:

### Pie Chart
Groups expenses by category and calculates total spending distribution — helping users understand where their money is going.

### Bar Chart
Calculates and visualizes total spending across recent dates — providing a clear picture of spending patterns over time.

---

## Getting Started

```bash
# Clone the repository
git clone <your-repo-url>
cd expensemitra

# Install dependencies
pip install flask

# Run the application
python app.py
```

Then open your browser and navigate to `http://127.0.0.1:5000`.

---

## Conclusion

ExpenseMitra provides a clean and practical solution for personal expense management, demonstrating key concepts in:

- Backend development with Flask
- Database operations with SQLite
- Data visualization with charts
- Form validation and error handling
- CSV data export
- Modular application design