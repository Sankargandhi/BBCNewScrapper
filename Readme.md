# Python News Headlines Scraper

## Week 3 – Day 5 Assignment

### Overview
This project is a simple Python web-scraping application that extracts the top five news headlines from BBC News and displays them in the terminal.

The application uses Python Requests to fetch the webpage and BeautifulSoup to parse the HTML content and extract headlines.

### Technologies Used
- Python 3
- Requests
- BeautifulSoup4
- HTML Parsing

### Project Structure

```text
Day5/
│
├── venv/
├── headlines.py
├── requirements.txt
└── README.md
```

### Prerequisites
- Python 3 installed
- pip package manager
- Internet connectivity

### Installation and Setup

**1. Clone the repository**

```bash
git clone <your-github-repository-url>
cd Day5
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the virtual environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

### Execution

Run the following command:

```bash
python headlines.py
```

### Expected Output

The application fetches the latest available BBC News headlines and displays five unique headlines in the terminal.

```text
Top 5 BBC News Headlines
-----------------------------------
1. First news headline
2. Second news headline
3. Third news headline
4. Fourth news headline
5. Fifth news headline
```

*Note: Actual headlines will vary depending on the latest news available.*

### Key Features

- Fetches news content using Python Requests.
- Checks HTTP response status.
- Parses HTML using BeautifulSoup.
- Extracts news headlines.
- Removes empty and duplicate entries.
- Displays up to five numbered headlines.
- Handles situations where fewer than five headlines are available.
- Uses a browser-like User-Agent header.

### Learning Outcomes

Through this assignment, I learned:

- How to fetch webpage content using Python Requests.
- How to parse HTML using BeautifulSoup.
- How to identify HTML elements for web scraping.
- How to extract and clean text data.
- How to handle HTTP errors and missing data.
- How to organize and execute a Python project using a virtual environment.

### Author
Sankar Gandhi

### Assignment
Week 3 – Day 5 | Python Web Scraping