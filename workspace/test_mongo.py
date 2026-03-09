#!/usr/bin/env python3
import yaml
from pymongo import MongoClient

# 读取配置
with open("mongodb_conf.yml", "r", encoding="utf-8") as f:
    cfg = yaml.safe_load(f)

uri = cfg.get("uri")

try:
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    # This will force a call to server
    client.server_info()
    print("✅ MongoDB 连接成功：", uri)
except Exception as e:
    print("❌ MongoDB 连接失败：", e)

# 试着插入一条文档到测试集合
db = client["stock_db"]
coll = db["test_collection"]
result = coll.insert_one({"hello":"world"})
print("Inserted _id:", result.inserted_id)
print("验证读取...")
print(coll.find_one({"hello":"world"}))

# 清理
coll.delete_one({"_id": result.inserted_id})
client.close()
