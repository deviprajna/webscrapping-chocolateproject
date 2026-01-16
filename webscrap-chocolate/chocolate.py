from bs4 import BeautifulSoup
import requests
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# content is html code from url
webpage = requests.get("https://content.codecademy.com/courses/beautifulsoup/cacao/index.html")
webpage_data = webpage.content
soup = BeautifulSoup(webpage_data, "html.parser")


rating_tag = soup.find_all(attrs={"class": "Rating"})
ratings = []

for x in rating_tag[1:]:
  ratings.append(float(x.get_text()))
plt.hist(ratings)
plt.show()
company_tags = soup.find_all(attrs={"class":"Company"})
company_name = []

for name in company_tags[1:]:
  company_name.append(name.get_text())

dict = {"Company": company_name, "Rating": ratings}
company_df = pd.DataFrame.from_dict(dict)

mean_ratings = company_df.groupby("Company").Rating.mean()
ten_best = mean_ratings.nlargest(10)

cocoa_percent = soup.find_all(attrs={"class": "CocoaPercent"})
cocoa_percents = []
for percentage in cocoa_percent[1:]:
  cocoa_percent_float = float(percentage.get_text().strip('%'))
  cocoa_percents.append(cocoa_percent_float)

dict = {"Company": company_name, "Rating": ratings, "CocoaPercentage": cocoa_percents}
choco_df = pd.DataFrame.from_dict(dict)

plt.scatter(choco_df.CocoaPercentage, choco_df.Rating)
z = np.polyfit(choco_df.CocoaPercentage, choco_df.Rating, 1)
line_function = np.poly1d(z)
plt.plot(choco_df.CocoaPercentage, line_function(choco_df.CocoaPercentage), "r--")
plt.show()
plt.clf()




