
# Making a GET request to the website of choice: 
# Website to scrape https://books.toscrape.com/

import requests 

from bs4 import BeautifulSoup #bs means BeautifulSoup

def scrape():
    url = 'https://books.toscrape.com/' 
    
    response = requests.get(url) #request lib to get this URL
    
    #Parsing the HMTL doc.
    #BS constructor followed by passing in HTML string & built-in Python HTML parser for a nagigable tree
    soup = BeautifulSoup(response.text, 'html.parser') 
    
    #print(soup) #a more decorated output thanks to BS
    
    #Now we select specific things we are interested in
    #In this case title. So based on HTML structure, I want title from the <a> tag
    
    for title in soup.select('h3 a'): #loop because select returns a list of the matches
        title_of_book = title.get("title")
        
        print(title_of_book)
        print("\n")
    
if __name__ == '__main__':
    scrape() #upon calling this script, run the scrape function to scrape the url listed.
    
    