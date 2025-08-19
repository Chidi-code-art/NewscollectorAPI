import requests #for http requests
import json

API_KEY = "99796a59dd2c487eb5877b9847d29cd7"  #API key to scrape the data from the jumia site
URL = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"

# Send request
response = requests.get(URL)

# Convert response to JSON
data = response.json()

# Print headlines
print("Top News Headlines:")
for article in data["articles"][:5]:  # Show top 5
    print("-", article["title"])

# Save full response to a file
with open("news_data.json", "w") as f:
    json.dump(data, f, indent=4)

print("\nSaved to news_data.json")
