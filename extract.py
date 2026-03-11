import json
from utils import read_gzip_files
from db_config import create , insert_into_db
from parsel import Selector


TABLE_NAME = 'toters_products'
DIR_PATH = r"C:\Users\hemanshu.marwadi\Desktop\Himanshu Marwadi\toters"
def extract_jsondata(json_data):
    toters_info = []
    selector = Selector(json_data)
    data_information = selector.jmespath('data')
    for info in data_information:
        result = {}
        result['product_id'] = info.jmespath('id').get()
        result['product_name'] = info.jmespath('title').get()
        result['product_description'] = info.jmespath('description').get()
        result['category_id'] = info.jmespath('category_id').get()
        result['diet_info'] = json.dumps(info.jmespath('nutrition_facts.nutrition_info.diet_info').get() or {})
        result['product_IMG'] = json.dumps(info.jmespath('imgs').get())
        result['measurement_unit'] = info.jmespath('measurement_unit').get()
        result['measurement_value'] = info.jmespath('measurement_value').get()
        result['price'] = info.jmespath('original_price').get()
        result['price_usd'] = float(info.jmespath('original_price_usd').get())
        result['store_item_id'] = info.jmespath('store_item_id').get()
        result['store_id'] = info.jmespath('store_id').get()
        result['stock_level'] = info.jmespath('stock_level').get()
        result['is_available'] = info.jmespath('is_available').get()
        result['currency'] = info.jmespath('local_currency').get()
        toters_info.append(result)
        
    return toters_info
        


def main():
    create(TABLE_NAME)
    raw_data = read_gzip_files(DIR_PATH)
    
    for raw in raw_data:
        all_results = extract_jsondata(json.dumps(raw))
        
        for product in all_results:
            insert_into_db(table_name=TABLE_NAME, data=product)
       
        
     
if __name__ == '__main__':
    main()