#!/usr/bin/env python3
"""
简单的使用示例：如何使用random_select_100函数
"""

from random_select import random_select_100, create_sample_array

# 示例用法
if __name__ == "__main__":
    # 创建一个包含1-1000的数组
    my_array = list(range(1, 1001))
    
    # 随机选择100个元素
    selected_elements = random_select_100(my_array)
    
    print(f"从{len(my_array)}个元素中随机选择了{len(selected_elements)}个元素")
    print(f"选择的前10个元素: {selected_elements[:10]}")
    
    # 如果你有自己的数组，可以这样使用：
    # your_array = [1, 2, 3, 4, 5, ...]  # 你的数组
    # result = random_select_100(your_array)