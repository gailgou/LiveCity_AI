# 宜居城市筛选条件配置

# 气温条件 (单位: ℃)
TEMPERATURE_CONFIG = {
    'annual_avg_min': 15,
    'annual_avg_max': 25,
    'max_temp_max': 32,
    'min_temp_min': 0
}

# 空气质量条件 (单位: μg/m³)
AIR_QUALITY_CONFIG = {
    'annual_pm25_max': 35
}

# 房价条件 (单位: 元/平方米)
HOUSING_PRICE_CONFIG = {
    'min': 6000,
    'max': 12000
}

# 医疗资源条件
MEDICAL_CONFIG = {
    'tertiary_hospitals_min': 2
}

# 交通条件
TRANSPORT_CONFIG = {
    'has_high_speed_rail': True,
    'has_airport': True
}

# 数据源配置
DATA_SOURCES = {
    'weather': 'https://www.weather.com.cn/',
    'air_quality': 'https://www.aqistudy.cn/',
    'housing_price': 'https://www.anjuke.com/',
    'medical': 'https://www.haodf.com/',
    'transport': 'https://www.12306.cn/'
}
