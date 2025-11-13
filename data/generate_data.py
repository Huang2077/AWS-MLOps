import pandas as pd
import json
from faker import Faker
import random

fake = Faker()

# --- Period A: 传统电商业务 ---
templates_A = [
    {"intent": "query_order_status", "text": "My order #{} hasn't arrived yet."},
    {"intent": "query_order_status", "text": "Where is my package? Order ID: {}"},
    {"intent": "query_order_status", "text": "Can I get a shipping update for {}?"},
    {"intent": "return_item", "text": "I need to return this item, {}. It's broken."},
    {"intent": "return_item", "text": "How do I start a return for order #{}?"},
    {"intent": "return_item", "text": "The {} I bought doesn't fit, I want a refund."},
]
items_A = ["t-shirt", "jeans", "sneakers", "coffee mug", "book"]

# --- Period B: 新智能家居业务 (漂移) ---
templates_B = [
    {"intent": "tech_support_wifi", "text": "My new smart bulb {} won't connect to the Wi-Fi."},
    {"intent": "tech_support_wifi", "text": "Why is my smart plug {} offline?"},
    {"intent": "tech_support_pairing", "text": "I can't pair the smart speaker {} with my phone."},
    {"intent": "tech_support_pairing", "text": "Bluetooth pairing failed for {}. Help!"},
    {"intent": "tech_support_firmware", "text": "How do I update the firmware on my smart lock {}?"},
    {"intent": "tech_support_firmware", "text": "The {} device says 'firmware update required'."},
]
items_B = ["AuraGlow Bulb", "ConnectaPlug", "EchoSphere Mini", "SecureLock v2"]

def generate_data(templates, items, num_samples):
    data = []
    for _ in range(num_samples):
        template = random.choice(templates)
        item = random.choice(items)
        order_id = fake.random_number(digits=8)
        
        # 格式化文本
        try:
            text = template["text"].format(order_id if "{}" in template["text"] and template["text"].index("{}") < 25 else item)
        except:
             text = template["text"].format(item)
             
        data.append({
            "intent": template["intent"],
            "text": text
        })
    return data

def save_as_jsonl(data, filename):
    with open(filename, 'w') as f:
        for entry in data:
            f.write(json.dumps(entry) + '\n')
    print(f"Generated {len(data)} samples and saved to {filename}")

if __name__ == "__main__":
    output_dir = "data/output"
    
    # Period A (训练/测试数据)
    data_train_A = generate_data(templates_A, items_A, 1000)
    data_test_A = generate_data(templates_A, items_A, 200)
    
    # Period B (漂移数据, 用于未来监控)
    data_drift_B = generate_data(templates_B, items_B, 300)

    # 保存文件
    save_as_jsonl(data_train_A, f"{output_dir}/train_period_A.jsonl")
    save_as_jsonl(data_test_A, f"{output_dir}/test_period_A.jsonl")
    save_as_jsonl(data_drift_B, f"{output_dir}/drift_period_B.jsonl")