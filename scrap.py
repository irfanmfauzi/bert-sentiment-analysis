from google_play_scraper import reviews_all
import csv


result = reviews_all(
    'id.co.bri.merchant',
    sleep_milliseconds=0,  # defaults to 0
    lang='id',  # defaults to 'en'
    country='id',  # defaults to 'us'
)

# litst key
# reviewId
# userName
# content
# score
# thumbsUpCount
filteredData = []
for review in result:
    filteredData.append({
        "reviewId": review["reviewId"],
        "userName": review["userName"],
        "content": review["content"],
        "score": review["score"],
        "thumbsUpCount": review["thumbsUpCount"]
    })

with open("brimerchant_scrapping_review.csv", "w", newline="") as csvfile:
    field_names = ["reviewId", "userName", "content", "score", "thumbsUpCount"]
    writer = csv.DictWriter(csvfile, fieldnames=field_names, delimiter=";")
    writer.writeheader()
    writer.writerows(filteredData)
