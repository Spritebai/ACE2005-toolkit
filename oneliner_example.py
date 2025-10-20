#!/usr/bin/env python3
"""
最简洁的随机选择100个元素示例
"""

import random

# 示例1: 最简单的用法（一行代码）
array = list(range(1, 1001))  # 创建1到1000的数组
selected = random.sample(array, 100)  # 随机选择100个不重复的元素

print(f"从{len(array)}个元素中随机选择了100个:")
print(f"选择的元素: {selected[:20]}...{selected[-20:]}")
print(f"共{len(selected)}个元素，无重复")

print("\n" + "="*50)

# 示例2: 如果你已经有一个数组
my_data = ['数据' + str(i) for i in range(1, 301)]  # 假设这是你的数据
random_100 = random.sample(my_data, 100)

print(f"从你的数据中随机选择100个:")
print(f"前5个: {random_100[:5]}")
print(f"后5个: {random_100[-5:]}")

print("\n" + "="*50)

# 示例3: 允许重复选择
array_small = list(range(1, 51))  # 只有50个元素
selected_with_replacement = random.choices(array_small, k=100)  # 允许重复

print(f"从{len(array_small)}个元素中选择100个（允许重复）:")
print(f"结果: {selected_with_replacement[:30]}...")
print(f"唯一元素数: {len(set(selected_with_replacement))}")

print("\n" + "="*50)
print("总结：")
print("- random.sample(array, 100): 不重复地选择100个元素")
print("- random.choices(array, k=100): 允许重复地选择100个元素")
print("- 如果数组长度<100，sample会报错，choices不会")