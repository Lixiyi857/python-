import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 使用黑体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 读取CSV文件
df = pd.read_csv(r'c:\Users\MATEBOOK14S\Desktop\data\国际数据国际市场月度商品价格.csv', encoding='cp936', engine='python', skiprows=3, header=0)

# 过滤掉非日期行
df = df[df['时间'].str.contains('年', na=False)]

# 显示数据概览
print("数据概览:")
print(df.head())

# 计算相关性矩阵
numeric_cols = df.select_dtypes(include=[np.number]).columns
correlation_matrix = df[numeric_cols].corr()

print("\n相关性矩阵:")
print(correlation_matrix)

# 分析主要关系
print("\n主要关系分析:")
# 能源与非能源
energy_non_energy = correlation_matrix.loc['国际市场能源价格指数(2010=100)(%)', '国际市场非能源价格指数(2010=100)(%)']
print(f"能源价格指数与非能源价格指数的相关性: {energy_non_energy:.2f}")

# 农产品与食品
agri_food = correlation_matrix.loc['国际市场农产品价格指数(2010=100)(%)', '国际市场食品价格指数(2010=100)(%)']
print(f"农产品价格指数与食品价格指数的相关性: {agri_food:.2f}")

# 原材料与金属
raw_metal = correlation_matrix.loc['国际市场原材料价格指数(2010=100)(%)', '国际市场基本金属(不含矿)价格指数(2010=100)(%)']
print(f"原材料价格指数与基本金属价格指数的相关性: {raw_metal:.2f}")

# 贵金属与其他
precious_metal = correlation_matrix['国际市场贵金属价格指数(2010=100)(%)'].sort_values(ascending=False)
print(f"\n贵金属价格指数与其他指数的相关性 (前5):")
print(precious_metal.head(5))

# 绘图
# 1. 时间序列图
df['时间'] = pd.to_datetime(df['时间'], format='%Y年%m月')
df = df.sort_values('时间')

plt.figure(figsize=(14, 8))
for col in numeric_cols:
    plt.plot(df['时间'], df[col], label=col)
plt.title('国际市场商品价格指数时间序列')
plt.xlabel('时间')
plt.ylabel('指数值 (%)')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(r'c:\Users\MATEBOOK14S\Desktop\data\time_series.png')
print("\n时间序列图已保存为 time_series.png")

# 2. 相关性热力图
plt.figure(figsize=(12, 10))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title('商品价格指数相关性热力图')
plt.tight_layout()
plt.savefig(r'c:\Users\MATEBOOK14S\Desktop\data\correlation_heatmap.png')
print("相关性热力图已保存为 correlation_heatmap.png")

# 3. 贵金属价格与其他指数的散点图（示例）
plt.figure(figsize=(10, 6))
plt.scatter(df['国际市场贵金属价格指数(2010=100)(%)'], df['国际市场饮料价格指数(2010=100)(%)'])
plt.title('贵金属价格指数 vs 饮料价格指数')
plt.xlabel('贵金属价格指数 (%)')
plt.ylabel('饮料价格指数 (%)')
plt.grid(True)
plt.tight_layout()
plt.savefig(r'c:\Users\MATEBOOK14S\Desktop\data\precious_vs_beverage.png')
print("贵金属 vs 饮料散点图已保存为 precious_vs_beverage.png")