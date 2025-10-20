#!/usr/bin/env python3
"""
随机从数组中选择100个元素的Python脚本

支持以下功能：
1. 从数组中随机选择100个元素（不重复）
2. 处理数组长度小于100的情况
3. 支持不同数据类型的数组
"""

import random
import sys
from typing import List, Any, Union


def random_select_100(arr: List[Any], sample_size: int = 100, allow_duplicates: bool = False) -> List[Any]:
    """
    从数组中随机选择指定数量的元素
    
    Args:
        arr: 输入数组
        sample_size: 要选择的元素数量，默认为100
        allow_duplicates: 是否允许重复选择，默认为False（不重复）
    
    Returns:
        包含随机选择元素的列表
    
    Raises:
        ValueError: 当数组为空或参数无效时
    """
    if not arr:
        raise ValueError("输入数组不能为空")
    
    if sample_size <= 0:
        raise ValueError("选择数量必须大于0")
    
    # 如果不允许重复且数组长度小于要选择的数量
    if not allow_duplicates and len(arr) < sample_size:
        print(f"警告: 数组长度({len(arr)})小于要选择的数量({sample_size})，将返回所有元素")
        return arr.copy()
    
    # 如果允许重复或数组长度足够
    if allow_duplicates:
        # 允许重复选择
        return random.choices(arr, k=sample_size)
    else:
        # 不允许重复选择
        return random.sample(arr, min(sample_size, len(arr)))


def create_sample_array(size: int = 1000, data_type: str = "int") -> List[Any]:
    """
    创建示例数组用于测试
    
    Args:
        size: 数组大小
        data_type: 数据类型 ("int", "float", "string")
    
    Returns:
        示例数组
    """
    if data_type == "int":
        return list(range(1, size + 1))
    elif data_type == "float":
        return [round(random.uniform(0, 100), 2) for _ in range(size)]
    elif data_type == "string":
        return [f"item_{i}" for i in range(1, size + 1)]
    else:
        raise ValueError("不支持的数据类型")


def main():
    """主函数，演示随机选择功能"""
    print("=== Python 随机选择数组元素演示 ===\n")
    
    # 示例1：从整数数组中选择100个元素
    print("示例1：从1000个整数中随机选择100个")
    int_array = create_sample_array(1000, "int")
    selected_ints = random_select_100(int_array)
    print(f"原数组长度: {len(int_array)}")
    print(f"选择的元素数量: {len(selected_ints)}")
    print(f"前10个选择的元素: {selected_ints[:10]}")
    print()
    
    # 示例2：从字符串数组中选择100个元素
    print("示例2：从500个字符串中随机选择100个")
    string_array = create_sample_array(500, "string")
    selected_strings = random_select_100(string_array)
    print(f"原数组长度: {len(string_array)}")
    print(f"选择的元素数量: {len(selected_strings)}")
    print(f"前5个选择的元素: {selected_strings[:5]}")
    print()
    
    # 示例3：处理数组长度小于100的情况
    print("示例3：从50个元素中选择100个（数组长度不足）")
    small_array = create_sample_array(50, "int")
    selected_small = random_select_100(small_array)
    print(f"原数组长度: {len(small_array)}")
    print(f"选择的元素数量: {len(selected_small)}")
    print(f"所有选择的元素: {selected_small}")
    print()
    
    # 示例4：允许重复选择
    print("示例4：从50个元素中选择100个（允许重复）")
    selected_with_duplicates = random_select_100(small_array, allow_duplicates=True)
    print(f"原数组长度: {len(small_array)}")
    print(f"选择的元素数量: {len(selected_with_duplicates)}")
    print(f"前20个选择的元素: {selected_with_duplicates[:20]}")
    print()
    
    # 示例5：自定义数组
    print("示例5：自定义数组示例")
    custom_array = ['apple', 'banana', 'cherry', 'date', 'elderberry', 'fig', 'grape'] * 20
    selected_custom = random_select_100(custom_array, sample_size=30)
    print(f"原数组长度: {len(custom_array)}")
    print(f"选择的元素数量: {len(selected_custom)}")
    print(f"选择的元素: {selected_custom}")


if __name__ == "__main__":
    # 设置随机种子以便复现结果（可选）
    # random.seed(42)
    
    main()