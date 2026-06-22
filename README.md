# 💰 记账工具

Python Web 记账工具，基于 Streamlit + SQLite3，零额外依赖。

## 功能

- **添加账目** — 金额、分类、日期、备注
- **查看列表** — 按月份和分类筛选，底部合计
- **删除账目** — 按 ID 查询确认后删除
- **分类统计** — 柱状图 + 统计表（笔数、合计、占比）

## 分类

餐饮 | 交通 | 购物 | 娱乐 | 居住 | 其他

## 启动 123

```bash
pip install streamlit
streamlit run app.py
```

## 项目结构

```
├── app.py              # 入口 + 侧边栏导航
├── config.py           # 预设分类
├── database.py         # SQLite 增删查统计
├── views/              # 页面模块
│   ├── add_record.py
│   ├── delete_record.py
│   ├── statistics.py
│   └── view_records.py
└── requirements.txt
```
