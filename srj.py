# from bs4 import BeautifulSoup
# import requests
# import csv

# source = requests.get('http://coreyms.com').text

# soup = BeautifulSoup(source, 'lxml')

# csv_file = open('cms_scrape.csv', 'w')

# csv_writer = csv.writer(csv_file)
# csv_writer.writerow(['headline', 'summary', 'video_link'])

# for article in soup.find_all('article'):
#     headline = article.h2.a.text
#     print(headline)

#     summary = article.find('div', class_='entry-content').p.text
#     print(summary)

#     try:
#         vid_src = article.find('iframe', class_='youtube-player')['src']

#         vid_id = vid_src.split('/')[4]
#         vid_id = vid_id.split('?')[0]

#         yt_link = f'https://youtube.com/watch?v={vid_id}'
#     except Exception as e:
#         yt_link = None

#     print(yt_link)

#     print()

#     csv_writer.writerow([headline, summary, yt_link])

# csv_file.close()                               


# from bs4 import BeautifulSoup
# import requests
# import csv

# headers = {'User-Agent': 'Mozilla/5.0'}
# source = requests.get('http://coreyms.com', headers=headers).text

# soup = BeautifulSoup(source, 'lxml')

# with open('cms_scrape.csv', 'w', newline='', encoding='utf-8') as csv_file:
#     csv_writer = csv.writer(csv_file)
#     csv_writer.writerow(['headline', 'summary', 'video_link'])

#     for article in soup.find_all('article'):
#         try:
#             headline = article.h2.a.text
#         except AttributeError:
#             headline = None

#         try:
#             summary = article.find('div', class_='entry-content').p.text
#         except AttributeError:
#             summary = None

#         iframe = article.find('iframe', class_='youtube-player')
#         if iframe and 'src' in iframe.attrs:
#             vid_src = iframe['src']
#             vid_id = vid_src.split('/')[4].split('?')[0]
#             yt_link = f'https://youtube.com/watch?v={vid_id}'
#         else:
#             yt_link = None

#         print(headline, summary, yt_link, sep="\n", end="\n\n")
#         csv_writer.writerow([headline, summary, yt_link])






