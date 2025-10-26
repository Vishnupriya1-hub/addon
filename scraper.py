import requests
from bs4 import BeautifulSoup

url="https://www.geeksforgeeks.org/python-programming-language/"

response = requests.get(url)


if response.status_code == 200:
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    
    articles = soup.find_all('h2', class_='post-title')  

    
    for idx, article in enumerate(articles, start=1):
        print(f"{idx}. {article.text.strip()}")
else:
    print("Failed to retrieve the webpage. Status code:", response.status_code)

