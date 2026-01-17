SXWNL (寿星万年历 Python 版)
SXWNL 是基于许剑伟先生的“寿星万年历” JS 源码重构而来的高精度天文历法计算库。并将核心天文系数（VSOP87, ELP2000）抽离为结构化的 JSON 文件，支持数千年跨度的公农历转换、二十四节气精确时刻、以及干支纪年等功能。

🌟 特性
极高精度：节气时刻与合朔时刻计算误差通常在秒级。
超宽跨度：支持从公元前 4713 年到公元 9999 年的计算。
性能优化：核心天文系数采用二进制缓存加载，启动速度极快。
无依赖设计：纯 Python 实现，无需安装重量级科学计算库。


📂 项目结构
sxwnl_project/
├── sxwnl/               # 库的核心包
│   ├── __init__.py      # 关键：暴露简洁接口
│   ├── eph0.py          # 基础天文算法
│   ├── lunar.py         # 农历核心逻辑
│   ├── wnl.py     # 获取全量历法信息
│   ├── coefficients_earth.json
│   └── coefficients_moon.json
├── setup.py             # 安装脚本
├── README.md            # 项目说明
└── test_demo.py         # 用户测试示例


📦 安装
在项目根目录下运行：

Bash

pip install .
或者使用开发模式安装：

Bash

pip install -e .
🚀 快速开始
1. 获取农历信息
Bash

git clone [https://github.com/BlueLotus777/sxwnl.git](https://github.com/BlueLotus777/sxwnl.git)
cd sxwnl
pip install .

2. 基本使用示例
使用 wnl.py 中的封装函数获取全量历法信息：
Python

from sxwnl import calendar

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)


from wnl import get_full_calendar_info

# 查询 2024年2月10日（正月初一）北京时间 12:00 的信息
# 默认经度为 120 (北京)
result = get_full_calendar_info(2024, 2, 10, 12, 0)

# 输出农历信息
lunar = result['lunar']
print(f"农历：{lunar['Lmc']}月{lunar['Ldc']} ({lunar['ShX']}年)")

# 输出八字信息
bazi = result['bazi']
print(f"八字：{bazi['year']} {bazi['month']} {bazi['day']}")

# 输出节气
for jq in result['jieqi']:
    print(f"{jq['name']}: {jq['time']}")



🛠 开发与调试
如果你需要深度定制开发，可以直接调用底层模块：
eph0.py: 获取儒略日 toJD 或太阳经度 sunLon。
lunar.py: 使用 SSQ 类计算精确的合朔时刻。

📈 精度参考
本项目计算结果与《中国天文年历》保持高度一致：
节气时刻：误差通常在 ±2 秒以内。
合朔时刻：误差通常在 ±3 秒以内。

🤝 贡献与反馈
如果你在测试中发现日期或节气偏移，请提交 Issue。欢迎通过 Pull Request 贡献代码。

📜 许可证
本项目基于 MIT License 开源。
本项目核心算法源自许剑伟先生的寿星万年历，特此致谢。