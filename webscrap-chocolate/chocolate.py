# import library
from bs4 import BeautifulSoup
import requests
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# content is html code from url
webpage = requests.get("https://content.codecademy.com/courses/beautifulsoup/cacao/index.html")
webpage_data = webpage.content

# parse the html use BeautifulSoup, you can use html.parser or lxml
soup = BeautifulSoup(webpage_data, "html.parser")

# extract all atribut in tag class rating
rating_tag = soup.find_all(attrs={"class": "Rating"})
ratings = [] # initialized empty list as a container for rating

# logic to get text from rating tag
for x in rating_tag[1:]:
  ratings.append(float(x.get_text())) # convert rating text to float and add to list
plt.hist(ratings) # create histogram chart of chocolate rating
plt.show() # show the image 

 
# extract all atribut in tag class Company
company_tags = soup.find_all(attrs={"class":"Company"})
company_name = [] # create empty list as a container for company

# logic to get text from company tag
for name in company_tags[1:]:
  company_name.append(name.get_text()) # get text from tag, then add to list

# create dictionary and convert to pandas DataFrame
dict = {"Company": company_name, "Rating": ratings}
company_df = pd.DataFrame.from_dict(dict)

# Calculate average rating for each company
mean_ratings = company_df.groupby("Company").Rating.mean()
ten_best = mean_ratings.nlargest(10) # get top 10 best company

# extract all atribut in tag class CocoaPercent
cocoa_percent = soup.find_all(attrs={"class": "CocoaPercent"})
cocoa_percents = [] # create empty list as a container for cocoa percent

# logic to get percent from cocoapercent tag
for percentage in cocoa_percent[1:]:
  cocoa_percent_float = float(percentage.get_text().strip('%')) # convert text to float and remove symbol
  cocoa_percents.append(cocoa_percent_float) # add to list


# create dictionary and convert to pandas DataFrame
dict = {"Company": company_name, "Rating": ratings, "CocoaPercentage": cocoa_percents}
choco_df = pd.DataFrame.from_dict(dict)

# create scatter plot CocoaPercentage vs rating
plt.scatter(choco_df.CocoaPercentage, choco_df.Rating)

z = np.polyfit(choco_df.CocoaPercentage, choco_df.Rating, 1)
line_function = np.poly1d(z)
plt.plot(choco_df.CocoaPercentage, line_function(choco_df.CocoaPercentage), "r--")
plt.show() 
plt.clf() # clear the current figure for any subsequent plots




