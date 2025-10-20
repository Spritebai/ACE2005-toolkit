#!/usr/bin/env python3
"""
随机选择数组中100个元素的示例程序
Demonstrates different methods to randomly select 100 elements from an array
"""

import random
import numpy as np


def method1_random_sample(array, k=100):
    """
    使用 random.sample() 随机选择k个不重复的元素
    
    Args:
        array: 输入数组
        k: 要选择的元素数量
    
    Returns:
        随机选择的k个元素组成的列表
    """
    # 如果数组长度小于k，返回所有元素
    if len(array) < k:
        print(f"警告: 数组长度({len(array)})小于{k}，返回所有元素")
        return list(array)
    
    return random.sample(array, k)


def method2_random_choices(array, k=100):
    """
    使用 random.choices() 随机选择k个元素（允许重复）
    
    Args:
        array: 输入数组
        k: 要选择的元素数量
    
    Returns:
        随机选择的k个元素组成的列表（可能包含重复元素）
    """
    return random.choices(array, k=k)


def method3_numpy_choice(array, k=100, replace=False):
    """
    使用 numpy.random.choice() 随机选择k个元素
    
    Args:
        array: 输入数组
        k: 要选择的元素数量
        replace: 是否允许重复选择
    
    Returns:
        随机选择的k个元素组成的numpy数组
    """
    arr = np.array(array)
    
    # 如果不允许重复且数组长度小于k，调整k的值
    if not replace and len(arr) < k:
        print(f"警告: 数组长度({len(arr)})小于{k}，返回所有元素")
        k = len(arr)
    
    return np.random.choice(arr, size=k, replace=replace)


def method4_shuffle_and_slice(array, k=100):
    """
    通过打乱数组然后切片的方式选择k个元素
    
    Args:
        array: 输入数组
        k: 要选择的元素数量
    
    Returns:
        随机选择的k个元素组成的列表
    """
    array_copy = list(array).copy()
    random.shuffle(array_copy)
    
    # 如果数组长度小于k，返回所有元素
    if len(array_copy) < k:
        print(f"警告: 数组长度({len(array_copy)})小于{k}，返回所有元素")
        return array_copy
    
    return array_copy[:k]


def method5_reservoir_sampling(array, k=100):
    """
    使用水塘抽样算法（Reservoir Sampling）选择k个元素
    适合处理大型数据流或未知大小的数据集
    
    Args:
        array: 输入数组或可迭代对象
        k: 要选择的元素数量
    
    Returns:
        随机选择的k个元素组成的列表
    """
    reservoir = []
    
    for i, item in enumerate(array):
        if i < k:
            reservoir.append(item)
        else:
            # 以 k/(i+1) 的概率替换reservoir中的元素
            j = random.randint(0, i)
            if j < k:
                reservoir[j] = item
    
    return reservoir


def demo_with_different_arrays():
    """演示不同类型数组的随机选择"""
    
    print("=" * 60)
    print("随机选择数组中100个元素的示例")
    print("=" * 60)
    
    # 示例1：整数数组
    print("\n示例1: 从整数数组中随机选择100个元素")
    int_array = list(range(1, 1001))  # 创建1到1000的整数数组
    selected_ints = method1_random_sample(int_array, 100)
    print(f"原数组长度: {len(int_array)}")
    print(f"选择的前10个元素: {selected_ints[:10]}")
    print(f"选择的元素数量: {len(selected_ints)}")
    
    # 示例2：字符串数组
    print("\n示例2: 从字符串数组中随机选择100个元素")
    string_array = [f"元素_{i}" for i in range(1, 501)]
    selected_strings = method1_random_sample(string_array, 100)
    print(f"原数组长度: {len(string_array)}")
    print(f"选择的前5个元素: {selected_strings[:5]}")
    print(f"选择的元素数量: {len(selected_strings)}")
    
    # 示例3：混合类型数组
    print("\n示例3: 从混合类型数组中随机选择100个元素")
    mixed_array = list(range(50)) + ['a', 'b', 'c'] * 50 + [1.1, 2.2, 3.3] * 30
    selected_mixed = method1_random_sample(mixed_array, 100)
    print(f"原数组长度: {len(mixed_array)}")
    print(f"选择的前10个元素: {selected_mixed[:10]}")
    print(f"选择的元素数量: {len(selected_mixed)}")
    
    # 示例4：数组长度小于100的情况
    print("\n示例4: 当数组长度小于100时")
    small_array = list(range(1, 51))
    selected_small = method1_random_sample(small_array, 100)
    print(f"原数组长度: {len(small_array)}")
    print(f"选择的元素数量: {len(selected_small)}")
    
    # 示例5：使用NumPy数组
    print("\n示例5: 使用NumPy数组")
    np_array = np.arange(1, 501)
    selected_np = method3_numpy_choice(np_array, 100, replace=False)
    print(f"原数组长度: {len(np_array)}")
    print(f"选择的前10个元素: {selected_np[:10]}")
    print(f"选择的元素数量: {len(selected_np)}")
    print(f"数据类型: {type(selected_np)}")


def compare_methods():
    """比较不同方法的特点"""
    
    print("\n" + "=" * 60)
    print("不同随机选择方法的比较")
    print("=" * 60)
    
    # 创建测试数组
    test_array = list(range(1, 201))
    
    # 方法1：random.sample（不重复）
    print("\n方法1: random.sample（不允许重复）")
    result1 = method1_random_sample(test_array, 100)
    print(f"结果长度: {len(result1)}")
    print(f"是否有重复: {len(result1) != len(set(result1))}")
    print(f"前5个元素: {result1[:5]}")
    
    # 方法2：random.choices（允许重复）
    print("\n方法2: random.choices（允许重复）")
    result2 = method2_random_choices(test_array, 100)
    print(f"结果长度: {len(result2)}")
    print(f"是否有重复: {len(result2) != len(set(result2))}")
    print(f"唯一元素数量: {len(set(result2))}")
    print(f"前5个元素: {result2[:5]}")
    
    # 方法3：numpy.random.choice（可选择是否重复）
    print("\n方法3: numpy.random.choice（不允许重复）")
    result3 = method3_numpy_choice(test_array, 100, replace=False)
    print(f"结果长度: {len(result3)}")
    print(f"是否有重复: {len(result3) != len(set(result3))}")
    print(f"前5个元素: {result3[:5]}")
    
    # 方法4：打乱后切片
    print("\n方法4: 打乱后切片（不允许重复）")
    result4 = method4_shuffle_and_slice(test_array, 100)
    print(f"结果长度: {len(result4)}")
    print(f"是否有重复: {len(result4) != len(set(result4))}")
    print(f"前5个元素: {result4[:5]}")
    
    # 方法5：水塘抽样
    print("\n方法5: 水塘抽样（不允许重复）")
    result5 = method5_reservoir_sampling(test_array, 100)
    print(f"结果长度: {len(result5)}")
    print(f"是否有重复: {len(result5) != len(set(result5))}")
    print(f"前5个元素: {result5[:5]}")


def performance_test():
    """性能测试：比较不同方法的执行时间"""
    import time
    
    print("\n" + "=" * 60)
    print("性能测试：选择100个元素的执行时间")
    print("=" * 60)
    
    # 创建不同大小的测试数组
    sizes = [1000, 10000, 100000]
    
    for size in sizes:
        print(f"\n测试数组大小: {size}")
        test_array = list(range(size))
        
        # 测试方法1
        start = time.time()
        for _ in range(100):
            method1_random_sample(test_array, 100)
        end = time.time()
        print(f"  random.sample: {(end - start) * 10:.4f}ms (平均)")
        
        # 测试方法3
        start = time.time()
        for _ in range(100):
            method3_numpy_choice(test_array, 100)
        end = time.time()
        print(f"  numpy.choice: {(end - start) * 10:.4f}ms (平均)")
        
        # 测试方法4
        start = time.time()
        for _ in range(100):
            method4_shuffle_and_slice(test_array, 100)
        end = time.time()
        print(f"  shuffle & slice: {(end - start) * 10:.4f}ms (平均)")


def practical_example():
    """实用示例：从文件列表中随机选择100个文件"""
    
    print("\n" + "=" * 60)
    print("实用示例：处理实际数据")
    print("=" * 60)
    
    # 示例：从数据集中随机选择样本
    print("\n从数据集中随机选择100个样本:")
    
    # 模拟数据集（实际应用中可能是从文件或数据库读取）
    dataset = []
    for i in range(1000):
        dataset.append({
            'id': i,
            'value': random.randint(1, 100),
            'category': random.choice(['A', 'B', 'C', 'D']),
            'score': round(random.uniform(0, 1), 2)
        })
    
    # 随机选择100个样本
    selected_samples = random.sample(dataset, 100)
    
    # 统计选中样本的信息
    categories = {}
    total_score = 0
    for sample in selected_samples:
        categories[sample['category']] = categories.get(sample['category'], 0) + 1
        total_score += sample['score']
    
    print(f"选择的样本数量: {len(selected_samples)}")
    print(f"各类别分布: {categories}")
    print(f"平均分数: {total_score / len(selected_samples):.2f}")
    print(f"前3个样本: ")
    for i, sample in enumerate(selected_samples[:3], 1):
        print(f"  {i}. ID={sample['id']}, Value={sample['value']}, "
              f"Category={sample['category']}, Score={sample['score']}")


def main():
    """主函数"""
    # 设置随机种子以确保可重现性（可选）
    random.seed(42)
    np.random.seed(42)
    
    # 运行各种演示
    demo_with_different_arrays()
    compare_methods()
    performance_test()
    practical_example()
    
    # 简单示例：最常用的方法
    print("\n" + "=" * 60)
    print("最简单的使用方法")
    print("=" * 60)
    
    # 创建一个示例数组
    my_array = list(range(1, 501))  # 1到500的数组
    
    # 随机选择100个元素（不重复）
    selected = random.sample(my_array, 100)
    
    print(f"\n从包含{len(my_array)}个元素的数组中随机选择了100个元素")
    print(f"选择的元素（前20个）: {selected[:20]}")
    print(f"选择的元素（后20个）: {selected[-20:]}")
    
    # 验证没有重复
    print(f"\n验证：")
    print(f"  选择的元素数量: {len(selected)}")
    print(f"  唯一元素数量: {len(set(selected))}")
    print(f"  是否有重复: {'是' if len(selected) != len(set(selected)) else '否'}")


if __name__ == "__main__":
    main()