# Douban Top 250 Scraper

一个使用 Python、Requests 和 Beautiful Soup 编写的豆瓣 Top250 电影爬虫。

## 功能

- 自动爬取豆瓣 Top250 的全部 10 页
- 获取电影中文名
- 获取电影评分
- 获取电影详情链接
- 将结果保存为 CSV 文件

## 项目结构

```text
douban-top250-scraper/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    └── douban_top250.csv
```

## 安装依赖

```bash
python -m pip install -r requirements.txt
```

## 运行项目

```bash
python main.py
```

## 输出结果

爬取结果会保存在：

```text
data/douban_top250.csv
```

CSV 文件包含以下字段：

- `title`：电影名称
- `rating`：电影评分
- `link`：电影详情页链接

## 使用技术

- Python
- Requests
- Beautiful Soup
- CSV

## 注意事项

本项目仅用于学习 Python 和网页爬虫。

请控制请求频率，不要对网站发送高频请求。