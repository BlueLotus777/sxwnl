# 调用方式：
# UTF-8编码
from wnl import convert

# 输入阳历时间，返回农历、八字、节气信息
result = convert(2024, 2, 10, 8, 30)  # 年、月、日、时、分

# 返回结构
print(result['lunar'])   # 农历信息
print(result['bazi'])    # 八字信息  
print(result['jieqi'])   # 该年24节气

# 返回数据结构
{
    'input': {'year': 2024, 'month': 2, 'day': 10, 'hour': 8, 'minute': 30, 'longitude': 116.4},
    
    'lunar': {
        'Lyear2': '甲辰',      # 干支年
        'ShX': '龙',           # 生肖
        'Lleap': '',           # 闰月标记（闰月时为'闰'）
        'Lmc': '正',           # 农历月名
        'Ldc': '初一',         # 农历日名
        'week': '六'           # 星期
    },
    
    'bazi': {
        'bz_jn': '甲辰',       # 年柱
        'bz_jy': '丙寅',       # 月柱
        'bz_jr': '甲辰',       # 日柱
        'bz_js': '戊辰',       # 时柱
        'bz_zty': '08:01:26'   # 真太阳时
    },
    
    'jieqi': [                 # 该年24节气列表
        {'name': '冬至', 'date': '2023-12-22', 'time': '11:27:09', 'jd': ...},
        {'name': '小寒', 'date': '2024-01-06', 'time': '04:49:09', 'jd': ...},
        ...
    ]
}