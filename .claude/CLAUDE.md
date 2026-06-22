# 记账工具 — Finance

Python Web 记账工具，技术栈 **Streamlit + SQLite3**，面向编程新手，代码按职责拆分为独立模块。

## 项目结构

```
Finance/
├── app.py                  # 入口：页面导航 + 会话初始化
├── config.py               # 常量：预设分类
├── database.py             # 数据库：建表、增删查、统计
├── pages/
│   ├── __init__.py
│   ├── add_record.py       # 添加账目
│   ├── view_records.py     # 查看列表（筛选 + 表格）
│   ├── delete_record.py    # 删除账目
│   └── statistics.py       # 分类统计（柱状图 + 统计表）
├── data.db                 # SQLite 数据库（自动生成，已 gitignore）
└── requirements.txt
```

## 功能

| 功能 | 说明 |
|---|---|
| 添加账目 | 网页表单填写金额、分类、日期、备注 |
| 查看列表 | 按月份和分类筛选，表格展示，底部合计 |
| 删除账目 | 输入 ID 查询确认后删除 |
| 分类统计 | 按月份筛选，柱状图 + 统计表（笔数、合计、占比） |

## 技术要点

- **Streamlit**：Web UI 框架，`st.cache_resource` 缓存数据库连接
- **SQLite3**：Python 内置，`check_same_thread=False` 适配 Streamlit 多线程
- **图表**：使用 Streamlit 内置 `st.bar_chart`，无需额外依赖
- **依赖**：仅需 `streamlit` 一个包

## 数据库

```sql
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL,
    note TEXT DEFAULT '',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

预设分类：`餐饮`、`交通`、`购物`、`娱乐`、`居住`、`其他`

## 各模块职责

| 文件 | 职责 |
|---|---|
| `config.py` | `CATEGORIES` 列表常量 |
| `database.py` | `init_db()` / `add_record()` / `get_records()` / `get_record_by_id()` / `delete_record()` / `get_statistics()` / `get_available_months()` |
| `app.py` | 入口，`st.sidebar.radio` 导航，调用各 page 的 `show()` |
| `pages/add_record.py` | `show()` — 表单输入 → 写入数据库 |
| `pages/view_records.py` | `show()` — 筛选控件 + `st.dataframe` + 合计 |
| `pages/delete_record.py` | `show()` — ID 查询 → 展示确认 → 删除 |
| `pages/statistics.py` | `show()` — 月份筛选 + `st.bar_chart` + 统计表 |

## 启动方式

```bash
pip install streamlit
streamlit run app.py
```

## 沟通方式

- 默认中文回复；代码、命令、变量名、文件路径保持英文
- 结论先行，简洁直接，不先铺垫背景
- 不谄媚，不夸"这是个很好的问题"，不以"当然可以"开头
- 给真实判断 —— 方案有问题直接指出，发现更好做法主动说明

## Git

- 不自动 `git commit` 或 `git push`，除非我明确要求
- 提交前先展示将要提交的变更摘要
- commit message 使用简洁英文

## 红线操作

以下操作即使在 auto-accept 模式下也必须先问我：
- 删除文件、目录或 git 历史
- 修改 `.env`、密钥、token、证书、CI/CD 配置
- `git push`、`git rebase`、`git reset --hard`、强制推送
- 公开发布（`npm publish`、生产部署等）
