
import requests
from bs4 import BeautifulSoup

# BBC News URL
URL = "https://www.bbc.com/news"

# Browser-like request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}


def get_headlines():
    try:
        # Step 1: Fetch the webpage
        response = requests.get(
            URL,
            headers=headers,
            timeout=10
        )

        # Step 2: Check HTTP status
        response.raise_for_status()

        # Step 3: Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Step 4: Identify headline elements
        # Candidate BBC headline selector; verify against live HTML.
        items = soup.select(
            'h2[data-testid="card-headline"], '
            'h3[data-testid="card-headline"]'
        )

        # Step 5: Extract unique, non-empty headlines
        headlines = []
        seen = set()

        for item in items:
            headline = item.get_text(" ", strip=True)

            if headline and headline not in seen:
                headlines.append(headline)
                seen.add(headline)

            if len(headlines) == 5:
                break

        # Step 6: Print results
        print("\nTop 5 BBC News Headlines")
        print("-" * 35)

        if not headlines:
            print("No headlines found.")
            print("The website structure or selector may have changed.")
            return

        for index, headline in enumerate(headlines, start=1):
            print(f"{index}. {headline}")

        if len(headlines) < 5:
            print(f"\nOnly {len(headlines)} headlines found.")

    except requests.exceptions.RequestException as error:
        print(f"Error fetching BBC News: {error}")


if __name__ == "__main__":
    get_headlines()
