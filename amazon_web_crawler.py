import os
import re
import scrapy
from scrapy.crawler import CrawlerProcess
import pandas as pd


class AmazonSpider(scrapy.Spider):
    name = 'amazonscrape'
    custom_settings = {
        'DOWNLOAD_DELAY': 5,
    }
    file = 'produt_ids.xlsx'
    df = pd.read_excel(file,usecols="A")
    global urls
    urls = []
    for id in df.values:
        id = str(id[0]).strip()
        if len(id) > 0 and id != ' ':
            urls.append('https://www.amazon.com/dp/'+id)

    def start_requests(self):
        start_urls = urls[0]
        yield scrapy.Request(start_urls, callback = self.parse)
        
    def parse(self, response):
        img = response.css('#imgTagWrapperId img::attr(src)').extract()
        img_url = ''
        if len(img) > 0:
            img_url = img[0]
        
        product_title = response.css('#productTitle::text').get().strip()
        product_price = response.css('#corePrice_feature_div span::text').get().strip()
        descrption = response.css('.apm-top .a-spacing-mini::text').getall()
        if len(descrption) == 0:
            descrption = response.css('#aplus .a-spacing-mini::text').getall()
        descrption = ','.join(descrption).strip()
        specs_keys = response.css('#productOverview_feature_div .a-text-bold::text').getall()
        specs_values = response.css('.a-span9 .a-size-base::text').getall()
        specs_values = specs_values[-len(specs_keys):]
        specs = {specs_keys[i]: specs_values[i] for i in range(len(specs_keys))}
        about = response.css('#feature-bullets .a-list-item::text').getall()
        about = ''.join(about).strip()
        info_keys = response.css('.prodDetSectionEntry::text').getall()
        info_values = response.css('.prodDetAttrValue::text').getall()
        info_keys_clean = []
        info_val_clean = []
        for info_key in info_keys:
            key = info_key.strip()
            if key == 'Customer Reviews' or key == 'Best Sellers Rank':
                index = info_keys.index(info_key)
                info_keys.pop(index)
                continue
            info_keys_clean.append(key)
        for info_value in info_values:
            val = re.sub('\\n|\\u200e','',info_value).strip()
            info_val_clean.append(val)
        information_dict = {f"{info_keys_clean[i]}": f"{info_val_clean[i]}" for i in range(len(info_keys_clean))}

        #validations
        id = response.request.url
        id = id.split('/')[-1].strip()

        brand = ''
        if 'Brand' in specs.keys():
            brand = specs['Brand']
        
        manufacturer = ''
        if 'Manufacturer' in information_dict.keys():
            manufacturer = information_dict['Manufacturer']
        
        product_dimensions = ''
        if 'Product Dimensions' in information_dict.keys():
            product_dimensions = information_dict['Product Dimensions']
        elif 'Package Dimensions' in information_dict.keys():
            product_dimensions = information_dict['Package Dimensions']

        item_weight = ''
        if 'Item Weight' in information_dict.keys():
            item_weight = information_dict['Item Weight']

        specs = f"{specs}"
        information_dict = f"{information_dict}"
        specs = specs.replace("'",'')
        information_dict = information_dict.replace("'",'')
        yield {
            'Product ID':id,
            'Url':response.request.url,
            'Product Title':product_title,
            'Product Price':product_price,
            'Brand':brand,
            'Manufacturer':manufacturer,
            'Product Dimensions':product_dimensions,
            'Item Weight':item_weight,
            'Image Url':img_url,
            'About This Item':about,
            'Description':descrption,
            'Product Information':information_dict,
            'Specifications':specs
        }
        for num in range(1,len(urls)):
            next_url = urls[num]
            if next_url is not None:
                next_url = response.urljoin(next_url)   
                yield(scrapy.Request(next_url,callback = self.parse))

process = CrawlerProcess(settings = {
    'USER_AGENT':[ 
	'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36', 
	'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36', 
	'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36', 
	'Mozilla/5.0 (iPhone; CPU iPhone OS 12_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148', 
	'Mozilla/5.0 (Linux; Android 11; SM-G960U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.72 Mobile Safari/537.36' 
] ,
    'FEED_URI':'Amazon_results.csv',
    'FEED_FORMAT':'csv'
})

process.crawl(AmazonSpider)
process.start()

def delete_duplicates():
    if os.path.exists("Amazon_results.csv"):
        df_new = pd.read_csv('Amazon_results.csv')
        indexes_list = df_new.index[df_new['Product ID']=='Product ID'].tolist()
        df_new.drop(indexes_list,inplace=True)
        data = df_new.drop_duplicates(subset ="Product ID")
        if os.path.exists("Amazon_results.csv"):
            os.remove("Amazon_results.csv")
        data.to_csv('C:/Users/user189/Desktop/amazon_crawler/Amazon_results.csv', index = False)

    if os.path.exists("Amazon_results.csv"):
        df_xl = pd.read_csv('Amazon_results.csv')
        xl = pd.ExcelWriter('C:/Users/user189/Desktop/amazon_crawler/Amazon_results.xlsx')
        df_xl.to_excel(xl, index=False)
        xl.save()

delete_duplicates()