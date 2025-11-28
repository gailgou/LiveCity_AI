import pandas as pd
from config import (
    TEMPERATURE_CONFIG,
    AIR_QUALITY_CONFIG,
    HOUSING_PRICE_CONFIG,
    MEDICAL_CONFIG,
    TRANSPORT_CONFIG
)
from data_fetcher import CityDataFetcher

def filter_livable_cities(data: pd.DataFrame) -> pd.DataFrame:
    """
    根据配置的条件筛选宜居城市
    
    参数:
        data: 包含所有城市数据的DataFrame
        
    返回:
        符合宜居条件的城市DataFrame
    """
    # 筛选气温条件
    filtered = data[(
        (data['annual_avg_temp'] >= TEMPERATURE_CONFIG['annual_avg_min']) &
        (data['annual_avg_temp'] <= TEMPERATURE_CONFIG['annual_avg_max']) &
        (data['max_temp'] <= TEMPERATURE_CONFIG['max_temp_max']) &
        (data['min_temp'] >= TEMPERATURE_CONFIG['min_temp_min'])
    )]
    
    # 筛选空气质量条件
    filtered = filtered[(
        data['annual_pm25'] <= AIR_QUALITY_CONFIG['annual_pm25_max']
    )]
    
    # 筛选房价条件
    filtered = filtered[(
        (data['avg_price'] >= HOUSING_PRICE_CONFIG['min']) &
        (data['avg_price'] <= HOUSING_PRICE_CONFIG['max'])
    )]
    
    # 筛选医疗资源条件
    filtered = filtered[(
        data['tertiary_hospitals'] >= MEDICAL_CONFIG['tertiary_hospitals_min']
    )]
    
    # 筛选交通条件
    if TRANSPORT_CONFIG['has_high_speed_rail']:
        filtered = filtered[filtered['has_high_speed_rail']]
    
    if TRANSPORT_CONFIG['has_airport']:
        filtered = filtered[filtered['has_airport']]
    
    return filtered

def main():
    """
    主函数，执行宜居城市筛选流程
    """
    print("=== 中国宜居城市筛选工具 ===")
    print("\n筛选条件:")
    print(f"1. 气温: 年均气温{ TEMPERATURE_CONFIG['annual_avg_min'] }-{ TEMPERATURE_CONFIG['annual_avg_max'] }℃, 最高不超过{ TEMPERATURE_CONFIG['max_temp_max'] }℃, 最低不低于{ TEMPERATURE_CONFIG['min_temp_min'] }℃")
    print(f"2. 空气质量: 年均PM2.5≤{ AIR_QUALITY_CONFIG['annual_pm25_max'] }μg/m³")
    print(f"3. 房价: 平均房价{ HOUSING_PRICE_CONFIG['min'] }-{ HOUSING_PRICE_CONFIG['max'] }元/平方米")
    print(f"4. 医疗资源: 三甲医院数量>{ MEDICAL_CONFIG['tertiary_hospitals_min'] }家")
    print(f"5. 交通设施: {'有高铁' if TRANSPORT_CONFIG['has_high_speed_rail'] else '无高铁'}且{'有机场' if TRANSPORT_CONFIG['has_airport'] else '无机场'}")
    
    # 获取城市数据
    print("\n正在获取城市数据...")
    fetcher = CityDataFetcher()
    city_data = fetcher.fetch_all_data()
    
    print(f"共获取到{ len(city_data) }个城市的数据")
    
    # 筛选宜居城市
    print("\n正在筛选宜居城市...")
    livable_cities = filter_livable_cities(city_data)
    
    print(f"\n筛选结果: 共找到{ len(livable_cities) }个符合条件的宜居城市")
    
    if not livable_cities.empty:
        print("\n宜居城市列表:")
        for index, city in livable_cities.iterrows():
            print(f"- { city['city'] }")
            print(f"  年均气温: { city['annual_avg_temp'] }℃, 最高气温: { city['max_temp'] }℃, 最低气温: { city['min_temp'] }℃")
            print(f"  年均PM2.5: { city['annual_pm25'] }μg/m³")
            print(f"  平均房价: { city['avg_price'] }元/平方米")
            print(f"  三甲医院数量: { city['tertiary_hospitals'] }家")
            print(f"  交通设施: {'有高铁' if city['has_high_speed_rail'] else '无高铁'}、{'有机场' if city['has_airport'] else '无机场'}")
            print()
    
    print("=== 筛选完成 ===")

if __name__ == "__main__":
    main()
