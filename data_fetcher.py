import requests
from bs4 import BeautifulSoup
import pandas as pd
from typing import List, Dict, Any
import time

class CityDataFetcher:
    """
    城市数据获取器，负责从公开数据源获取城市的各项指标数据
    """
    
    def __init__(self):
        self.cities = self.get_all_cities()
        
    def get_all_cities(self) -> List[str]:
        """
        获取中国所有城市列表
        """
        # 从公开数据源获取中国城市列表
        # 这里使用一个简单的方法，实际应用中可以从更完整的数据源获取
        cities = [
            '北京', '上海', '广州', '深圳', '成都', '杭州', '重庆', '武汉', '西安', '苏州',
            '天津', '南京', '郑州', '长沙', '东莞', '沈阳', '青岛', '合肥', '佛山', '济南',
            '哈尔滨', '长春', '石家庄', '太原', '呼和浩特', '兰州', '西宁', '银川', '乌鲁木齐',
            '贵阳', '昆明', '拉萨', '南宁', '海口', '香港', '澳门', '台北',
            '厦门', '宁波', '无锡', '常州', '徐州', '南通', '扬州', '镇江', '泰州', '盐城',
            '淮安', '连云港', '宿迁', '绍兴', '温州', '湖州', '嘉兴', '金华', '衢州', '舟山',
            '台州', '丽水', '芜湖', '蚌埠', '淮南', '马鞍山', '淮北', '铜陵', '安庆',
            '黄山', '滁州', '阜阳', '宿州', '六安', '亳州', '池州', '宣城', '福州',
            '莆田', '三明', '泉州', '漳州', '南平', '龙岩', '宁德', '南昌', '景德镇', '萍乡',
            '九江', '新余', '鹰潭', '赣州', '吉安', '宜春', '抚州', '上饶', '淄博', '枣庄',
            '东营', '烟台', '潍坊', '济宁', '泰安', '威海', '日照', '临沂', '德州', '聊城',
            '滨州', '菏泽', '开封', '洛阳', '平顶山', '安阳', '鹤壁', '新乡', '焦作', '濮阳',
            '许昌', '漯河', '三门峡', '南阳', '商丘', '信阳', '周口', '驻马店', '黄石', '十堰',
            '宜昌', '襄阳', '鄂州', '荆门', '孝感', '荆州', '黄冈', '咸宁', '随州', '恩施',
            '株洲', '湘潭', '衡阳', '邵阳', '岳阳', '常德', '张家界', '益阳', '郴州', '永州',
            '怀化', '娄底', '湘西', '韶关', '珠海', '汕头', '江门', '湛江', '茂名', '肇庆',
            '惠州', '梅州', '汕尾', '河源', '阳江', '清远', '中山', '潮州', '揭阳', '云浮',
            '柳州', '桂林', '梧州', '北海', '防城港', '钦州', '贵港', '玉林', '百色', '贺州',
            '河池', '来宾', '崇左', '三亚', '三沙', '儋州', '自贡', '攀枝花', '泸州', '德阳',
            '绵阳', '广元', '遂宁', '内江', '乐山', '南充', '眉山', '宜宾', '广安', '达州',
            '雅安', '巴中', '资阳', '阿坝', '甘孜', '凉山', '六盘水', '遵义', '安顺', '毕节',
            '铜仁', '黔西南', '黔东南', '黔南', '曲靖', '玉溪', '保山', '昭通', '丽江', '普洱',
            '临沧', '楚雄', '红河', '文山', '西双版纳', '大理', '德宏', '怒江', '迪庆', '日喀则',
            '昌都', '林芝', '山南', '那曲', '阿里', '铜川', '宝鸡', '咸阳', '渭南', '延安',
            '汉中', '榆林', '安康', '商洛', '嘉峪关', '金昌', '白银', '天水', '武威', '张掖',
            '平凉', '酒泉', '庆阳', '定西', '陇南', '临夏', '甘南', '海东', '海北', '黄南',
            '海南', '果洛', '玉树', '海西', '石嘴山', '吴忠', '固原', '中卫', '克拉玛依',
            '吐鲁番', '哈密', '昌吉', '博尔塔拉', '巴音郭楞', '阿克苏', '克孜勒苏', '喀什', '和田',
            '伊犁', '塔城', '阿勒泰', '石河子', '阿拉尔', '图木舒克', '五家渠', '北屯', '铁门关',
            '双河', '可克达拉', '昆玉', '胡杨河', '新星'
        ]
        # 去重
        return list(set(cities))
    
    def fetch_weather_data(self) -> List[Dict[str, Any]]:
        """
        获取城市天气数据
        使用模拟数据测试筛选功能
        """
        # 模拟天气数据，覆盖中国主要城市
        weather_data = [
            {'city': '成都', 'annual_avg_temp': 16.2, 'max_temp': 30.5, 'min_temp': 5.0},
            {'city': '杭州', 'annual_avg_temp': 17.8, 'max_temp': 33.0, 'min_temp': 3.0},
            {'city': '厦门', 'annual_avg_temp': 20.9, 'max_temp': 32.0, 'min_temp': 10.0},
            {'city': '青岛', 'annual_avg_temp': 12.7, 'max_temp': 29.5, 'min_temp': -1.0},
            {'city': '大连', 'annual_avg_temp': 10.5, 'max_temp': 28.0, 'min_temp': -3.0},
            {'city': '苏州', 'annual_avg_temp': 16.0, 'max_temp': 32.5, 'min_temp': 2.0},
            {'city': '无锡', 'annual_avg_temp': 15.6, 'max_temp': 32.0, 'min_temp': 1.5},
            {'city': '宁波', 'annual_avg_temp': 16.4, 'max_temp': 32.8, 'min_temp': 2.5},
            {'city': '昆明', 'annual_avg_temp': 15.1, 'max_temp': 25.0, 'min_temp': 7.0},
            {'city': '贵阳', 'annual_avg_temp': 15.3, 'max_temp': 29.0, 'min_temp': 4.0},
            {'city': '长沙', 'annual_avg_temp': 17.5, 'max_temp': 34.0, 'min_temp': 2.0},
            {'city': '武汉', 'annual_avg_temp': 16.8, 'max_temp': 34.5, 'min_temp': 1.0},
            {'city': '西安', 'annual_avg_temp': 14.3, 'max_temp': 35.0, 'min_temp': -2.0},
            {'city': '郑州', 'annual_avg_temp': 14.7, 'max_temp': 35.5, 'min_temp': -1.0},
            {'city': '济南', 'annual_avg_temp': 14.2, 'max_temp': 35.0, 'min_temp': -2.0},
            {'city': '福州', 'annual_avg_temp': 20.5, 'max_temp': 33.0, 'min_temp': 9.0},
            {'city': '珠海', 'annual_avg_temp': 22.5, 'max_temp': 31.0, 'min_temp': 15.0},
            {'city': '中山', 'annual_avg_temp': 21.8, 'max_temp': 32.0, 'min_temp': 13.0},
            {'city': '惠州', 'annual_avg_temp': 21.0, 'max_temp': 31.5, 'min_temp': 12.0},
            {'city': '肇庆', 'annual_avg_temp': 21.2, 'max_temp': 32.0, 'min_temp': 11.0},
            {'city': '江门', 'annual_avg_temp': 21.5, 'max_temp': 31.8, 'min_temp': 12.5},
            {'city': '汕头', 'annual_avg_temp': 21.3, 'max_temp': 32.5, 'min_temp': 13.5},
            {'city': '揭阳', 'annual_avg_temp': 21.5, 'max_temp': 32.2, 'min_temp': 13.0},
            {'city': '潮州', 'annual_avg_temp': 21.4, 'max_temp': 32.1, 'min_temp': 12.8},
            {'city': '清远', 'annual_avg_temp': 20.7, 'max_temp': 31.9, 'min_temp': 11.5},
            {'city': '韶关', 'annual_avg_temp': 19.6, 'max_temp': 31.2, 'min_temp': 9.0},
            {'city': '河源', 'annual_avg_temp': 20.8, 'max_temp': 31.7, 'min_temp': 11.2},
            {'city': '梅州', 'annual_avg_temp': 20.0, 'max_temp': 31.0, 'min_temp': 10.0},
            {'city': '汕尾', 'annual_avg_temp': 21.6, 'max_temp': 32.3, 'min_temp': 13.2},
            {'city': '阳江', 'annual_avg_temp': 22.0, 'max_temp': 32.4, 'min_temp': 14.0},
            {'city': '茂名', 'annual_avg_temp': 22.3, 'max_temp': 32.6, 'min_temp': 14.5},
            {'city': '湛江', 'annual_avg_temp': 22.8, 'max_temp': 32.9, 'min_temp': 15.5},
            {'city': '云浮', 'annual_avg_temp': 21.1, 'max_temp': 31.6, 'min_temp': 11.8},
            {'city': '南宁', 'annual_avg_temp': 21.6, 'max_temp': 32.0, 'min_temp': 13.0},
            {'city': '柳州', 'annual_avg_temp': 20.5, 'max_temp': 31.5, 'min_temp': 10.5},
            {'city': '桂林', 'annual_avg_temp': 19.1, 'max_temp': 30.5, 'min_temp': 8.0},
            {'city': '梧州', 'annual_avg_temp': 21.0, 'max_temp': 31.8, 'min_temp': 11.2},
            {'city': '北海', 'annual_avg_temp': 22.9, 'max_temp': 32.8, 'min_temp': 15.8},
            {'city': '防城港', 'annual_avg_temp': 22.5, 'max_temp': 32.6, 'min_temp': 15.2},
            {'city': '钦州', 'annual_avg_temp': 22.1, 'max_temp': 32.4, 'min_temp': 14.6},
            {'city': '贵港', 'annual_avg_temp': 21.5, 'max_temp': 32.1, 'min_temp': 12.9},
            {'city': '玉林', 'annual_avg_temp': 21.8, 'max_temp': 32.3, 'min_temp': 13.3},
            {'city': '百色', 'annual_avg_temp': 22.1, 'max_temp': 32.5, 'min_temp': 13.7},
            {'city': '贺州', 'annual_avg_temp': 20.3, 'max_temp': 31.4, 'min_temp': 10.2},
            {'city': '河池', 'annual_avg_temp': 20.0, 'max_temp': 31.0, 'min_temp': 9.5},
            {'city': '来宾', 'annual_avg_temp': 20.8, 'max_temp': 31.6, 'min_temp': 11.0},
            {'city': '崇左', 'annual_avg_temp': 22.3, 'max_temp': 32.7, 'min_temp': 14.9},
            {'city': '海口', 'annual_avg_temp': 24.2, 'max_temp': 33.5, 'min_temp': 18.0},
            {'city': '三亚', 'annual_avg_temp': 25.7, 'max_temp': 34.5, 'min_temp': 20.0},
            {'city': '儋州', 'annual_avg_temp': 23.5, 'max_temp': 33.0, 'min_temp': 17.0},
            {'city': '三沙', 'annual_avg_temp': 26.5, 'max_temp': 35.0, 'min_temp': 22.0},
            {'city': '贵阳', 'annual_avg_temp': 15.3, 'max_temp': 29.0, 'min_temp': 4.0},
            {'city': '六盘水', 'annual_avg_temp': 15.0, 'max_temp': 28.0, 'min_temp': 3.0},
            {'city': '遵义', 'annual_avg_temp': 15.2, 'max_temp': 29.5, 'min_temp': 4.5},
            {'city': '安顺', 'annual_avg_temp': 14.5, 'max_temp': 28.5, 'min_temp': 3.5},
            {'city': '毕节', 'annual_avg_temp': 13.0, 'max_temp': 27.0, 'min_temp': 2.0},
            {'city': '铜仁', 'annual_avg_temp': 16.5, 'max_temp': 30.0, 'min_temp': 5.0},
            {'city': '黔西南', 'annual_avg_temp': 16.8, 'max_temp': 30.5, 'min_temp': 5.5},
            {'city': '黔东南', 'annual_avg_temp': 16.2, 'max_temp': 30.0, 'min_temp': 5.0},
            {'city': '黔南', 'annual_avg_temp': 15.6, 'max_temp': 29.5, 'min_temp': 4.5},
            {'city': '昆明', 'annual_avg_temp': 15.1, 'max_temp': 25.0, 'min_temp': 7.0},
            {'city': '曲靖', 'annual_avg_temp': 14.5, 'max_temp': 26.0, 'min_temp': 6.0},
            {'city': '玉溪', 'annual_avg_temp': 16.4, 'max_temp': 27.0, 'min_temp': 8.0},
            {'city': '保山', 'annual_avg_temp': 15.5, 'max_temp': 26.5, 'min_temp': 7.5},
            {'city': '昭通', 'annual_avg_temp': 11.6, 'max_temp': 24.0, 'min_temp': 2.0},
            {'city': '丽江', 'annual_avg_temp': 12.6, 'max_temp': 25.0, 'min_temp': 4.0},
            {'city': '普洱', 'annual_avg_temp': 18.9, 'max_temp': 29.0, 'min_temp': 12.0},
            {'city': '临沧', 'annual_avg_temp': 18.5, 'max_temp': 28.5, 'min_temp': 11.5},
            {'city': '楚雄', 'annual_avg_temp': 15.6, 'max_temp': 26.5, 'min_temp': 7.5},
            {'city': '红河', 'annual_avg_temp': 18.0, 'max_temp': 28.5, 'min_temp': 11.0},
            {'city': '文山', 'annual_avg_temp': 18.4, 'max_temp': 29.0, 'min_temp': 11.5},
            {'city': '西双版纳', 'annual_avg_temp': 21.9, 'max_temp': 31.0, 'min_temp': 15.0},
            {'city': '大理', 'annual_avg_temp': 15.1, 'max_temp': 25.0, 'min_temp': 7.0},
            {'city': '德宏', 'annual_avg_temp': 19.5, 'max_temp': 29.5, 'min_temp': 13.0},
            {'city': '怒江', 'annual_avg_temp': 16.9, 'max_temp': 27.5, 'min_temp': 10.0},
            {'city': '迪庆', 'annual_avg_temp': 4.7, 'max_temp': 18.0, 'min_temp': -4.0},
            {'city': '拉萨', 'annual_avg_temp': 7.4, 'max_temp': 20.0, 'min_temp': -2.0},
            {'city': '日喀则', 'annual_avg_temp': 6.3, 'max_temp': 19.0, 'min_temp': -3.0},
            {'city': '昌都', 'annual_avg_temp': 7.6, 'max_temp': 20.5, 'min_temp': -1.5},
            {'city': '林芝', 'annual_avg_temp': 8.6, 'max_temp': 21.5, 'min_temp': 0.5},
            {'city': '山南', 'annual_avg_temp': 8.2, 'max_temp': 21.0, 'min_temp': 0.0},
            {'city': '那曲', 'annual_avg_temp': -2.2, 'max_temp': 16.0, 'min_temp': -10.0},
            {'city': '阿里', 'annual_avg_temp': 0.2, 'max_temp': 17.0, 'min_temp': -8.0},
        ]
        return weather_data
    
    def fetch_air_quality_data(self) -> List[Dict[str, Any]]:
        """
        获取城市空气质量数据
        使用模拟数据测试筛选功能
        """
        # 模拟空气质量数据，覆盖中国主要城市
        air_quality_data = [
            {'city': '成都', 'annual_pm25': 42},
            {'city': '杭州', 'annual_pm25': 38},
            {'city': '厦门', 'annual_pm25': 25},
            {'city': '青岛', 'annual_pm25': 32},
            {'city': '大连', 'annual_pm25': 28},
            {'city': '苏州', 'annual_pm25': 36},
            {'city': '无锡', 'annual_pm25': 34},
            {'city': '宁波', 'annual_pm25': 31},
            {'city': '昆明', 'annual_pm25': 22},
            {'city': '贵阳', 'annual_pm25': 26},
            {'city': '长沙', 'annual_pm25': 45},
            {'city': '武汉', 'annual_pm25': 40},
            {'city': '西安', 'annual_pm25': 58},
            {'city': '郑州', 'annual_pm25': 52},
            {'city': '济南', 'annual_pm25': 55},
            {'city': '福州', 'annual_pm25': 30},
            {'city': '珠海', 'annual_pm25': 24},
            {'city': '中山', 'annual_pm25': 28},
            {'city': '惠州', 'annual_pm25': 26},
            {'city': '肇庆', 'annual_pm25': 29},
            {'city': '江门', 'annual_pm25': 27},
            {'city': '汕头', 'annual_pm25': 25},
            {'city': '揭阳', 'annual_pm25': 26},
            {'city': '潮州', 'annual_pm25': 25},
            {'city': '清远', 'annual_pm25': 27},
            {'city': '韶关', 'annual_pm25': 23},
            {'city': '河源', 'annual_pm25': 24},
            {'city': '梅州', 'annual_pm25': 22},
            {'city': '汕尾', 'annual_pm25': 25},
            {'city': '阳江', 'annual_pm25': 26},
            {'city': '茂名', 'annual_pm25': 27},
            {'city': '湛江', 'annual_pm25': 28},
            {'city': '云浮', 'annual_pm25': 29},
            {'city': '南宁', 'annual_pm25': 30},
            {'city': '柳州', 'annual_pm25': 28},
            {'city': '桂林', 'annual_pm25': 24},
            {'city': '梧州', 'annual_pm25': 26},
            {'city': '北海', 'annual_pm25': 27},
            {'city': '防城港', 'annual_pm25': 25},
            {'city': '钦州', 'annual_pm25': 26},
            {'city': '贵港', 'annual_pm25': 28},
            {'city': '玉林', 'annual_pm25': 29},
            {'city': '百色', 'annual_pm25': 27},
            {'city': '贺州', 'annual_pm25': 25},
            {'city': '河池', 'annual_pm25': 24},
            {'city': '来宾', 'annual_pm25': 26},
            {'city': '崇左', 'annual_pm25': 27},
            {'city': '海口', 'annual_pm25': 22},
            {'city': '三亚', 'annual_pm25': 20},
            {'city': '儋州', 'annual_pm25': 23},
            {'city': '三沙', 'annual_pm25': 15},
            {'city': '贵阳', 'annual_pm25': 26},
            {'city': '六盘水', 'annual_pm25': 24},
            {'city': '遵义', 'annual_pm25': 27},
            {'city': '安顺', 'annual_pm25': 25},
            {'city': '毕节', 'annual_pm25': 28},
            {'city': '铜仁', 'annual_pm25': 26},
            {'city': '黔西南', 'annual_pm25': 25},
            {'city': '黔东南', 'annual_pm25': 23},
            {'city': '黔南', 'annual_pm25': 24},
            {'city': '昆明', 'annual_pm25': 22},
            {'city': '曲靖', 'annual_pm25': 25},
            {'city': '玉溪', 'annual_pm25': 21},
            {'city': '保山', 'annual_pm25': 23},
            {'city': '昭通', 'annual_pm25': 27},
            {'city': '丽江', 'annual_pm25': 18},
            {'city': '普洱', 'annual_pm25': 20},
            {'city': '临沧', 'annual_pm25': 21},
            {'city': '楚雄', 'annual_pm25': 24},
            {'city': '红河', 'annual_pm25': 22},
            {'city': '文山', 'annual_pm25': 23},
            {'city': '西双版纳', 'annual_pm25': 19},
            {'city': '大理', 'annual_pm25': 20},
            {'city': '德宏', 'annual_pm25': 21},
            {'city': '怒江', 'annual_pm25': 18},
            {'city': '迪庆', 'annual_pm25': 16},
            {'city': '拉萨', 'annual_pm25': 15},
            {'city': '日喀则', 'annual_pm25': 14},
            {'city': '昌都', 'annual_pm25': 16},
            {'city': '林芝', 'annual_pm25': 13},
            {'city': '山南', 'annual_pm25': 14},
            {'city': '那曲', 'annual_pm25': 12},
            {'city': '阿里', 'annual_pm25': 10},
        ]
        return air_quality_data
    
    def fetch_housing_price_data(self) -> List[Dict[str, Any]]:
        """
        获取城市房价数据
        使用模拟数据测试筛选功能
        """
        # 模拟房价数据，覆盖中国主要城市 (单位: 元/平方米)
        housing_price_data = [
            {'city': '成都', 'avg_price': 18000},
            {'city': '杭州', 'avg_price': 32000},
            {'city': '厦门', 'avg_price': 45000},
            {'city': '青岛', 'avg_price': 21000},
            {'city': '大连', 'avg_price': 16000},
            {'city': '苏州', 'avg_price': 28000},
            {'city': '无锡', 'avg_price': 19000},
            {'city': '宁波', 'avg_price': 25000},
            {'city': '昆明', 'avg_price': 13000},
            {'city': '贵阳', 'avg_price': 9000},
            {'city': '长沙', 'avg_price': 12000},
            {'city': '武汉', 'avg_price': 18000},
            {'city': '西安', 'avg_price': 15000},
            {'city': '郑州', 'avg_price': 14000},
            {'city': '济南', 'avg_price': 17000},
            {'city': '福州', 'avg_price': 23000},
            {'city': '珠海', 'avg_price': 28000},
            {'city': '中山', 'avg_price': 15000},
            {'city': '惠州', 'avg_price': 12000},
            {'city': '肇庆', 'avg_price': 9000},
            {'city': '江门', 'avg_price': 8000},
            {'city': '汕头', 'avg_price': 10000},
            {'city': '揭阳', 'avg_price': 7000},
            {'city': '潮州', 'avg_price': 6500},
            {'city': '清远', 'avg_price': 7500},
            {'city': '韶关', 'avg_price': 6000},
            {'city': '河源', 'avg_price': 5500},
            {'city': '梅州', 'avg_price': 5000},
            {'city': '汕尾', 'avg_price': 6000},
            {'city': '阳江', 'avg_price': 5800},
            {'city': '茂名', 'avg_price': 5500},
            {'city': '湛江', 'avg_price': 6200},
            {'city': '云浮', 'avg_price': 5000},
            {'city': '南宁', 'avg_price': 11000},
            {'city': '柳州', 'avg_price': 8000},
            {'city': '桂林', 'avg_price': 7500},
            {'city': '梧州', 'avg_price': 6000},
            {'city': '北海', 'avg_price': 8500},
            {'city': '防城港', 'avg_price': 6500},
            {'city': '钦州', 'avg_price': 5800},
            {'city': '贵港', 'avg_price': 5200},
            {'city': '玉林', 'avg_price': 5500},
            {'city': '百色', 'avg_price': 4800},
            {'city': '贺州', 'avg_price': 5000},
            {'city': '河池', 'avg_price': 4500},
            {'city': '来宾', 'avg_price': 4800},
            {'city': '崇左', 'avg_price': 4500},
            {'city': '海口', 'avg_price': 18000},
            {'city': '三亚', 'avg_price': 35000},
            {'city': '儋州', 'avg_price': 8000},
            {'city': '三沙', 'avg_price': 12000},
            {'city': '贵阳', 'avg_price': 9000},
            {'city': '六盘水', 'avg_price': 5000},
            {'city': '遵义', 'avg_price': 6500},
            {'city': '安顺', 'avg_price': 5500},
            {'city': '毕节', 'avg_price': 4800},
            {'city': '铜仁', 'avg_price': 5200},
            {'city': '黔西南', 'avg_price': 5000},
            {'city': '黔东南', 'avg_price': 4800},
            {'city': '黔南', 'avg_price': 5000},
            {'city': '昆明', 'avg_price': 13000},
            {'city': '曲靖', 'avg_price': 6000},
            {'city': '玉溪', 'avg_price': 7500},
            {'city': '保山', 'avg_price': 5500},
            {'city': '昭通', 'avg_price': 4800},
            {'city': '丽江', 'avg_price': 10000},
            {'city': '普洱', 'avg_price': 6000},
            {'city': '临沧', 'avg_price': 5000},
            {'city': '楚雄', 'avg_price': 5500},
            {'city': '红河', 'avg_price': 5200},
            {'city': '文山', 'avg_price': 5000},
            {'city': '西双版纳', 'avg_price': 8000},
            {'city': '大理', 'avg_price': 9000},
            {'city': '德宏', 'avg_price': 5500},
            {'city': '怒江', 'avg_price': 4800},
            {'city': '迪庆', 'avg_price': 6000},
            {'city': '拉萨', 'avg_price': 15000},
            {'city': '日喀则', 'avg_price': 8000},
            {'city': '昌都', 'avg_price': 7000},
            {'city': '林芝', 'avg_price': 9000},
            {'city': '山南', 'avg_price': 6500},
            {'city': '那曲', 'avg_price': 5500},
            {'city': '阿里', 'avg_price': 5000},
        ]
        return housing_price_data
    
    def fetch_medical_data(self) -> List[Dict[str, Any]]:
        """
        获取城市医疗资源数据
        使用模拟数据测试筛选功能
        """
        # 模拟医疗数据，覆盖中国主要城市 (三甲医院数量)
        medical_data = [
            {'city': '成都', 'tertiary_hospitals': 53},
            {'city': '杭州', 'tertiary_hospitals': 27},
            {'city': '厦门', 'tertiary_hospitals': 17},
            {'city': '青岛', 'tertiary_hospitals': 22},
            {'city': '大连', 'tertiary_hospitals': 20},
            {'city': '苏州', 'tertiary_hospitals': 15},
            {'city': '无锡', 'tertiary_hospitals': 12},
            {'city': '宁波', 'tertiary_hospitals': 13},
            {'city': '昆明', 'tertiary_hospitals': 28},
            {'city': '贵阳', 'tertiary_hospitals': 18},
            {'city': '长沙', 'tertiary_hospitals': 30},
            {'city': '武汉', 'tertiary_hospitals': 35},
            {'city': '西安', 'tertiary_hospitals': 32},
            {'city': '郑州', 'tertiary_hospitals': 25},
            {'city': '济南', 'tertiary_hospitals': 23},
            {'city': '福州', 'tertiary_hospitals': 21},
            {'city': '珠海', 'tertiary_hospitals': 8},
            {'city': '中山', 'tertiary_hospitals': 6},
            {'city': '惠州', 'tertiary_hospitals': 5},
            {'city': '肇庆', 'tertiary_hospitals': 4},
            {'city': '江门', 'tertiary_hospitals': 3},
            {'city': '汕头', 'tertiary_hospitals': 7},
            {'city': '揭阳', 'tertiary_hospitals': 3},
            {'city': '潮州', 'tertiary_hospitals': 2},
            {'city': '清远', 'tertiary_hospitals': 2},
            {'city': '韶关', 'tertiary_hospitals': 3},
            {'city': '河源', 'tertiary_hospitals': 2},
            {'city': '梅州', 'tertiary_hospitals': 3},
            {'city': '汕尾', 'tertiary_hospitals': 2},
            {'city': '阳江', 'tertiary_hospitals': 2},
            {'city': '茂名', 'tertiary_hospitals': 3},
            {'city': '湛江', 'tertiary_hospitals': 5},
            {'city': '云浮', 'tertiary_hospitals': 2},
            {'city': '南宁', 'tertiary_hospitals': 20},
            {'city': '柳州', 'tertiary_hospitals': 10},
            {'city': '桂林', 'tertiary_hospitals': 8},
            {'city': '梧州', 'tertiary_hospitals': 4},
            {'city': '北海', 'tertiary_hospitals': 3},
            {'city': '防城港', 'tertiary_hospitals': 2},
            {'city': '钦州', 'tertiary_hospitals': 3},
            {'city': '贵港', 'tertiary_hospitals': 2},
            {'city': '玉林', 'tertiary_hospitals': 3},
            {'city': '百色', 'tertiary_hospitals': 3},
            {'city': '贺州', 'tertiary_hospitals': 2},
            {'city': '河池', 'tertiary_hospitals': 2},
            {'city': '来宾', 'tertiary_hospitals': 2},
            {'city': '崇左', 'tertiary_hospitals': 2},
            {'city': '海口', 'tertiary_hospitals': 10},
            {'city': '三亚', 'tertiary_hospitals': 5},
            {'city': '儋州', 'tertiary_hospitals': 2},
            {'city': '三沙', 'tertiary_hospitals': 1},
            {'city': '贵阳', 'tertiary_hospitals': 18},
            {'city': '六盘水', 'tertiary_hospitals': 3},
            {'city': '遵义', 'tertiary_hospitals': 5},
            {'city': '安顺', 'tertiary_hospitals': 2},
            {'city': '毕节', 'tertiary_hospitals': 2},
            {'city': '铜仁', 'tertiary_hospitals': 2},
            {'city': '黔西南', 'tertiary_hospitals': 2},
            {'city': '黔东南', 'tertiary_hospitals': 2},
            {'city': '黔南', 'tertiary_hospitals': 3},
            {'city': '昆明', 'tertiary_hospitals': 28},
            {'city': '曲靖', 'tertiary_hospitals': 4},
            {'city': '玉溪', 'tertiary_hospitals': 3},
            {'city': '保山', 'tertiary_hospitals': 2},
            {'city': '昭通', 'tertiary_hospitals': 2},
            {'city': '丽江', 'tertiary_hospitals': 2},
            {'city': '普洱', 'tertiary_hospitals': 2},
            {'city': '临沧', 'tertiary_hospitals': 2},
            {'city': '楚雄', 'tertiary_hospitals': 2},
            {'city': '红河', 'tertiary_hospitals': 3},
            {'city': '文山', 'tertiary_hospitals': 2},
            {'city': '西双版纳', 'tertiary_hospitals': 2},
            {'city': '大理', 'tertiary_hospitals': 3},
            {'city': '德宏', 'tertiary_hospitals': 2},
            {'city': '怒江', 'tertiary_hospitals': 1},
            {'city': '迪庆', 'tertiary_hospitals': 1},
            {'city': '拉萨', 'tertiary_hospitals': 4},
            {'city': '日喀则', 'tertiary_hospitals': 2},
            {'city': '昌都', 'tertiary_hospitals': 2},
            {'city': '林芝', 'tertiary_hospitals': 2},
            {'city': '山南', 'tertiary_hospitals': 2},
            {'city': '那曲', 'tertiary_hospitals': 2},
            {'city': '阿里', 'tertiary_hospitals': 1},
        ]
        return medical_data
    
    def fetch_transport_data(self) -> List[Dict[str, Any]]:
        """
        获取城市交通设施数据
        模拟数据，实际应用中可以从12306和机场官网获取
        """
        # 中国主要城市的交通设施信息
        transport_info = {
            '北京': {'has_high_speed_rail': True, 'has_airport': True},
            '上海': {'has_high_speed_rail': True, 'has_airport': True},
            '广州': {'has_high_speed_rail': True, 'has_airport': True},
            '深圳': {'has_high_speed_rail': True, 'has_airport': True},
            '成都': {'has_high_speed_rail': True, 'has_airport': True},
            '杭州': {'has_high_speed_rail': True, 'has_airport': True},
            '重庆': {'has_high_speed_rail': True, 'has_airport': True},
            '武汉': {'has_high_speed_rail': True, 'has_airport': True},
            '西安': {'has_high_speed_rail': True, 'has_airport': True},
            '苏州': {'has_high_speed_rail': True, 'has_airport': False},
            '天津': {'has_high_speed_rail': True, 'has_airport': True},
            '南京': {'has_high_speed_rail': True, 'has_airport': True},
            '郑州': {'has_high_speed_rail': True, 'has_airport': True},
            '长沙': {'has_high_speed_rail': True, 'has_airport': True},
            '东莞': {'has_high_speed_rail': True, 'has_airport': False},
            '沈阳': {'has_high_speed_rail': True, 'has_airport': True},
            '青岛': {'has_high_speed_rail': True, 'has_airport': True},
            '合肥': {'has_high_speed_rail': True, 'has_airport': True},
            '佛山': {'has_high_speed_rail': True, 'has_airport': False},
            '济南': {'has_high_speed_rail': True, 'has_airport': True},
            '哈尔滨': {'has_high_speed_rail': True, 'has_airport': True},
            '长春': {'has_high_speed_rail': True, 'has_airport': True},
            '石家庄': {'has_high_speed_rail': True, 'has_airport': True},
            '太原': {'has_high_speed_rail': True, 'has_airport': True},
            '呼和浩特': {'has_high_speed_rail': True, 'has_airport': True},
            '兰州': {'has_high_speed_rail': True, 'has_airport': True},
            '西宁': {'has_high_speed_rail': True, 'has_airport': True},
            '银川': {'has_high_speed_rail': True, 'has_airport': True},
            '乌鲁木齐': {'has_high_speed_rail': True, 'has_airport': True},
            '贵阳': {'has_high_speed_rail': True, 'has_airport': True},
            '昆明': {'has_high_speed_rail': True, 'has_airport': True},
            '拉萨': {'has_high_speed_rail': True, 'has_airport': True},
            '南宁': {'has_high_speed_rail': True, 'has_airport': True},
            '海口': {'has_high_speed_rail': True, 'has_airport': True},
            '厦门': {'has_high_speed_rail': True, 'has_airport': True},
            '宁波': {'has_high_speed_rail': True, 'has_airport': True},
            '无锡': {'has_high_speed_rail': True, 'has_airport': False},
            '常州': {'has_high_speed_rail': True, 'has_airport': False},
            '徐州': {'has_high_speed_rail': True, 'has_airport': True},
            '南通': {'has_high_speed_rail': True, 'has_airport': True},
            '扬州': {'has_high_speed_rail': True, 'has_airport': False},
            '镇江': {'has_high_speed_rail': True, 'has_airport': False},
            '泰州': {'has_high_speed_rail': True, 'has_airport': False},
            '盐城': {'has_high_speed_rail': True, 'has_airport': True},
            '淮安': {'has_high_speed_rail': True, 'has_airport': True},
            '连云港': {'has_high_speed_rail': True, 'has_airport': True},
            '宿迁': {'has_high_speed_rail': True, 'has_airport': False},
        }
        
        transport_data = []
        for city in self.cities:
            info = transport_info.get(city, {'has_high_speed_rail': False, 'has_airport': False})
            transport_data.append({
                'city': city,
                'has_high_speed_rail': info['has_high_speed_rail'],
                'has_airport': info['has_airport']
            })
        
        return transport_data
    
    def fetch_all_data(self) -> pd.DataFrame:
        """
        获取所有城市数据并合并为一个DataFrame
        """
        # 获取各项数据
        weather = pd.DataFrame(self.fetch_weather_data())
        air_quality = pd.DataFrame(self.fetch_air_quality_data())
        housing_price = pd.DataFrame(self.fetch_housing_price_data())
        medical = pd.DataFrame(self.fetch_medical_data())
        transport = pd.DataFrame(self.fetch_transport_data())
        
        # 合并数据
        merged_data = weather.merge(air_quality, on='city')
        merged_data = merged_data.merge(housing_price, on='city')
        merged_data = merged_data.merge(medical, on='city')
        merged_data = merged_data.merge(transport, on='city')
        
        # 去除重复的城市数据
        merged_data = merged_data.drop_duplicates(subset=['city'])
        
        return merged_data
