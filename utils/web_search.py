import requests
from config.config import SERP_API_KEY

def search_web(query):
    try:
        url = f"https://serpapi.com/search?q={query}&api_key={SERP_API_KEY}"
        response = requests.get(url)
        data = response.json()

        results = []

        for item in data.get("organic_results", [])[:3]:
            snippet = item.get("snippet", "")
            if snippet:
                results.append(snippet)

        return " ".join(results)

    except Exception as e:
        print("Web search error:", e)
        return ""