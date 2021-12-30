from django.test import TestCase

# Create your tests here.


import easyocr
import ssl
# from pymongo import MongoClient
#
# mongo_client = MongoClient('mongodb://localhost:27017')
#
# db = mongo_client.db_name
# c = db.c_name

# import mongoengine
# conn = mongoengine.connect("modb")
# print(conn)



# OCR CODE
ssl._create_default_https_context = ssl._create_unverified_context

reader = easyocr.Reader(['ch_sim','en'],gpu=False)

result = reader.readtext('test001.png')

for i in result:
    print(i[-2:])