import urllib.request
#import requests
#res_parse_list = []


#response = requests.get('https://coinmarketcap.com/')
#response_text = response.text
#response_parse = response_text.split("<span>")
#for parse_elem_1 in response_parse:
#    if parse_elem_1.startswith("$"):
#        for parse_elem_2 in parse_elem_1.split("</span>"):
#           if parse_elem_2.startswith("$") and parse_elem_2[1].isdigit():
#                res_parse_list.append(parse_elem_2)

#bitcoin_rate = res_parse_list[5]
#print(bitcoin_rate)

#from bs4 import BeautifulSoup
#import requests
#response = requests.get('https://coinmarketcap.com/')
#if response.status_code == 200:
#    soup = BeautifulSoup(response.text, features='html.parser')
#    soup_list = soup.find_all("a",{"href": "currencies/bitcoin/markets"})
#    for elem in soup_list:
#        print(elem)

import  requests

res_parse_list = []

response = requests.get('https://www.kapitalbank.az/en/currency-rates')
response_text = response.text
response_parse = response_text.split("<span>")

for parse_elem_1 in response_parse:
    if parse_elem_1.startswith("$"):
        for parse_elem_2 in parse_elem_1.split("</span>"):
           if parse_elem_2.startswith("$") and parse_elem_2[1].isdigit():
                res_parse_list.append(parse_elem_2)

dollar_rate = float(res_parse_list[0])
class CurrencyConverter:
    def __init__(self, dollar):
        self.dollar = dollar

    def convert(self):
        return self.dollar * dollar_rate


dollar = float(input("Enter amount in USD: "))

converter = CurrencyConverter(dollar)

print("Amount in AZN:", round(converter.convert(), 2))

