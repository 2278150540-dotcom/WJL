import sqlite3
from datetime import datetime

import streamlit as st

DB_PATH = "data.db"


@st.cache_resource
def get_connection():
    """创建数据库连接（Streamlit 缓存复用）"""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """初始化数据库，建表"""
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            note TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()


def add_record(amount, category, date, note):
    """添加一条账目"""
    conn = get_connection()
    conn.execute(
        "INSERT INTO records (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note),
    )
    conn.commit()


def get_records(month=None, categories=None):
    """
    查询账目列表
    month: 'YYYY-MM' 字符串，筛选月份
    categories: 分类列表，多选筛选
    """
    conn = get_connection()
    sql = "SELECT * FROM records WHERE 1=1"
    params = []

    if month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(month)

    if categories:
        placeholders = ",".join(["?" for _ in categories])
        sql += f" AND category IN ({placeholders})"
        params.extend(categories)

    sql += " ORDER BY date DESC, id DESC"
    return conn.execute(sql, params).fetchall()


def get_record_by_id(record_id):
    """按 ID 查询单条记录"""
    conn = get_connection()
    return conn.execute("SELECT * FROM records WHERE id = ?", (record_id,)).fetchone()


def delete_record(record_id):
    """按 ID 删除记录，返回是否删除成功"""
    conn = get_connection()
    cursor = conn.execute("DELETE FROM records WHERE id = ?", (record_id,))
    conn.commit()
    return cursor.rowcount > 0


def get_statistics(month=None):
    """
    按分类统计金额和笔数
    返回 list[dict]: category, count, total
    """
    conn = get_connection()
    sql = "SELECT category, COUNT(*) as count, SUM(amount) as total FROM records WHERE 1=1"
    params = []

    if month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(month)

    sql += " GROUP BY category ORDER BY total DESC"
    return conn.execute(sql, params).fetchall()


def get_available_months():
    """获取有数据的所有月份列表"""
    conn = get_connection()
    rows = conn.execute(
        "SELECT DISTINCT strftime('%Y-%m', date) as month FROM records ORDER BY month DESC"
    ).fetchall()
    return [r["month"] for r in rows]
