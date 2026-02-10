import os
from exa_py import Exa

load_dotenv()
api_key = os.getenv("EXA_API_KEY")
exa = Exa(api_key)
query = input("Search: ")
results = exa.search(query)

for result in response.results:
  print(f'Title: {result.title}')
  print(f'URL: {result.url}')
  print()