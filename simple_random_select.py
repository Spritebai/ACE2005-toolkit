#!/usr/bin/env python3
"""
简单示例：随机选择数组中100个元素
"""

import random
import numpy as np


def simple_example():
    """最简单的使用示例"""
    print("=" * 50)
    print("随机选择数组中100个元素 - 简单示例")
    print("=" * 50)
    
    # 创建示例数组（1到500的整数）
    array = list(range(1, 501))
    
    # 方法1：使用random.sample（推荐，不允许重复）
    selected = random.sample(array, 100)
    
    print(f"\n原数组: 1到{len(array)}的整数")
    print(f"随机选择的100个元素:")
    print(f"前10个: {sorted(selected[:10])}")
    print(f"后10个: {sorted(selected[-10:])}")
    print(f"总共选择: {len(selected)}个元素")


def with_custom_array():
    """使用自定义数组的示例"""
    print("\n" + "=" * 50)
    print("自定义数组示例")
    print("=" * 50)
    
    # 创建自定义数组
    custom_array = ['apple', 'banana', 'orange', 'grape', 'mango'] * 50  # 250个元素
    
    # 随机选择100个元素（不重复）
    selected = random.sample(custom_array, 100)
    
    # 统计每种水果的数量
    fruit_count = {}
    for fruit in selected:
        fruit_count[fruit] = fruit_count.get(fruit, 0) + 1
    
    print(f"\n从{len(custom_array)}个水果中随机选择100个:")
    print("选中的水果分布:")
    for fruit, count in fruit_count.items():
        print(f"  {fruit}: {count}个")


def with_numpy():
    """使用NumPy的示例"""
    print("\n" + "=" * 50)
    print("使用NumPy随机选择")
    print("=" * 50)
    
    # 创建NumPy数组
    np_array = np.arange(1, 1001)  # 1到1000的数组
    
    # 使用NumPy随机选择100个元素（不重复）
    selected = np.random.choice(np_array, size=100, replace=False)
    
    print(f"\n从NumPy数组(1-{len(np_array)})中随机选择100个元素:")
    print(f"最小值: {np.min(selected)}")
    print(f"最大值: {np.max(selected)}")
    print(f"平均值: {np.mean(selected):.2f}")
    print(f"中位数: {np.median(selected):.2f}")


def handle_edge_cases():
    """处理边界情况"""
    print("\n" + "=" * 50)
    print("边界情况处理")
    print("=" * 50)
    
    # 情况1：数组长度小于100
    small_array = list(range(1, 51))  # 只有50个元素
    
    try:
        # 这会抛出异常，因为没有足够的元素
        selected = random.sample(small_array, 100)
    except ValueError as e:
        print(f"\n错误: {e}")
        print(f"解决方案: 返回所有可用元素")
        selected = random.sample(small_array, len(small_array))
        print(f"选择了{len(selected)}个元素（全部）: {selected[:10]}...")
    
    # 情况2：允许重复选择
    print("\n允许重复选择的情况:")
    small_array = list(range(1, 21))  # 只有20个元素
    selected_with_replacement = random.choices(small_array, k=100)
    
    print(f"从{len(small_array)}个元素中选择100个（允许重复）:")
    print(f"选择的元素数量: {len(selected_with_replacement)}")
    print(f"唯一元素数量: {len(set(selected_with_replacement))}")
    print(f"前20个: {selected_with_replacement[:20]}")


def main():
    """主函数"""
    # 设置随机种子（可选，用于复现结果）
    random.seed(42)
    np.random.seed(42)
    
    # 运行示例
    simple_example()
    with_custom_array()
    with_numpy()
    handle_edge_cases()
    
    # 最简洁的代码示例
    print("\n" + "=" * 50)
    print("最简洁的代码（3行）")
    print("=" * 50)
    print("""
import random
array = list(range(1, 1001))  # 你的数组
selected = random.sample(array, 100)  # 随机选择100个元素
    """)


if __name__ == "__main__":
    main()