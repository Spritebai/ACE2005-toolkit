#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
随机从数组中选择100个元素的工具函数
Utility functions to randomly select 100 elements from an array
"""

import random


def random_select_100(array):
    """
    从数组中随机选择100个元素
    Randomly select 100 elements from an array
    
    Args:
        array: 输入数组 (input array)
        
    Returns:
        包含100个随机选择元素的列表 (list containing 100 randomly selected elements)
        如果数组长度小于100，返回打乱后的整个数组 (if array length < 100, return shuffled array)
    """
    if len(array) < 100:
        # 如果数组长度小于100，返回打乱后的整个数组
        # If array length is less than 100, return the shuffled entire array
        result = array.copy()
        random.shuffle(result)
        print(f"警告: 数组长度 ({len(array)}) 小于100，返回打乱后的全部元素")
        print(f"Warning: Array length ({len(array)}) is less than 100, returning all shuffled elements")
        return result
    
    # 使用 random.sample 无重复地随机选择100个元素
    # Use random.sample to randomly select 100 elements without replacement
    return random.sample(array, 100)


def random_select_100_with_replacement(array):
    """
    从数组中有放回地随机选择100个元素（允许重复）
    Randomly select 100 elements from an array with replacement (duplicates allowed)
    
    Args:
        array: 输入数组 (input array)
        
    Returns:
        包含100个随机选择元素的列表（可能有重复）
        list containing 100 randomly selected elements (may contain duplicates)
    """
    return random.choices(array, k=100)


if __name__ == "__main__":
    # 示例1: 从较大的数组中选择100个元素
    # Example 1: Select 100 elements from a large array
    print("=" * 60)
    print("示例1: 从1000个元素中随机选择100个")
    print("Example 1: Randomly select 100 elements from 1000 elements")
    print("=" * 60)
    
    large_array = list(range(1000))  # 创建包含0-999的数组
    selected_100 = random_select_100(large_array)
    
    print(f"原数组长度: {len(large_array)}")
    print(f"Original array length: {len(large_array)}")
    print(f"选择的元素数量: {len(selected_100)}")
    print(f"Selected elements count: {len(selected_100)}")
    print(f"前10个选择的元素: {selected_100[:10]}")
    print(f"First 10 selected elements: {selected_100[:10]}")
    
    # 示例2: 从较小的数组中选择
    # Example 2: Select from a small array
    print("\n" + "=" * 60)
    print("示例2: 从50个元素中尝试选择100个")
    print("Example 2: Try to select 100 elements from 50 elements")
    print("=" * 60)
    
    small_array = list(range(50))
    selected_from_small = random_select_100(small_array)
    
    print(f"选择的元素数量: {len(selected_from_small)}")
    print(f"Selected elements count: {len(selected_from_small)}")
    print(f"所有选择的元素: {selected_from_small}")
    print(f"All selected elements: {selected_from_small}")
    
    # 示例3: 有放回地选择（允许重复）
    # Example 3: Select with replacement (allow duplicates)
    print("\n" + "=" * 60)
    print("示例3: 从50个元素中有放回地选择100个（允许重复）")
    print("Example 3: Select 100 elements with replacement from 50 elements")
    print("=" * 60)
    
    selected_with_replacement = random_select_100_with_replacement(small_array)
    
    print(f"选择的元素数量: {len(selected_with_replacement)}")
    print(f"Selected elements count: {len(selected_with_replacement)}")
    print(f"前20个选择的元素: {selected_with_replacement[:20]}")
    print(f"First 20 selected elements: {selected_with_replacement[:20]}")
    
    # 示例4: 从字符串数组中选择
    # Example 4: Select from string array
    print("\n" + "=" * 60)
    print("示例4: 从字符串数组中选择100个")
    print("Example 4: Select 100 elements from string array")
    print("=" * 60)
    
    string_array = [f"item_{i}" for i in range(500)]
    selected_strings = random_select_100(string_array)
    
    print(f"选择的元素数量: {len(selected_strings)}")
    print(f"Selected elements count: {len(selected_strings)}")
    print(f"前10个选择的元素: {selected_strings[:10]}")
    print(f"First 10 selected elements: {selected_strings[:10]}")
