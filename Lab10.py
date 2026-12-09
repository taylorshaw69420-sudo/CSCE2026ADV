# Lab 10: Web Scraping GitHub Top 45 Python Repositories with BeautifulSoup

import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

repos = []
page = 1

while len(repos) < 45:
    url = "https://github.com/topics/python?page={}".format(page)
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    articles = soup.find_all("article", class_="border")
    if not articles:
        break

    for article in articles:
        h3 = article.find("h3")
        links = h3.find_all("a") if h3 else []
        if len(links) < 2:
            continue

        user = links[0].get_text(strip=True)
        repository = links[1].get_text(strip=True)

        stars_el = article.find("span", id="repo-stars-counter-star")
        stars = stars_el.get_text(strip=True) if stars_el else "N/A"

        desc_el = article.find("p", class_="color-fg-muted")
        description = desc_el.get_text(strip=True) if desc_el else "(No description)"

        repos.append((user, repository, stars, description))
        if len(repos) == 45:
            break

    page += 1

for user, repository, stars, description in repos:
    print("{} / {} ({}):\n{}".format(user, repository, stars, description))
