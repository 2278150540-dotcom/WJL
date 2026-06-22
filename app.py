import streamlit as st

from database import init_db
from views import add_record, delete_record, statistics, view_records

# 页面配置
st.set_page_config(page_title="记账工具", page_icon="💰", layout="wide")

# 初始化数据库
init_db()

# 侧边栏导航
st.sidebar.title("💰 记账工具")
page = st.sidebar.radio("导航", ["添加账目", "查看列表", "删除账目", "分类统计"])

# 路由到对应页面
if page == "添加账目":
    add_record.show()
elif page == "查看列表":
    view_records.show()
elif page == "删除账目":
    delete_record.show()
elif page == "分类统计":
    statistics.show()
