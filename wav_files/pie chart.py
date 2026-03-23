import matplotlib.pyplot as plt
import numpy as np

# 创建三个饼状图
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# 为每个饼图生成一些示例数据（6个部分）
data1 = [156, 38, 27, 63, 84, 60]  # 第一个饼图的数据
data2 = [52, 19, 9, 21, 28, 15]  # 第二个饼图的数据
data3 = [104, 38, 18, 42, 56, 30]  # 第三个饼图的数据

# 标签（1-6）
labels = ['Animal Onomatopoeia', 'Ceremonial Audio', 'Everday Signals', 'Greetings', 'Regional Alarms', 'Specific Instrument']

# 颜色方案
colors = ['#ff9999', '#66b2ff', '#99ff99', '#ffcc99', '#ff99cc', '#c2c2f0']

# 绘制第一个饼图
axes[0].pie(data1, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
axes[0].set_title('Single-Choice MCQ[430]')

# 绘制第二个饼图
axes[1].pie(data2, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
axes[1].set_title('Multiple-Choice MCQ[144]')

# 绘制第三个饼图
axes[2].pie(data3, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
axes[2].set_title('True/False MCQ[288]')

# 调整布局
plt.tight_layout()

# 显示图表
plt.show()