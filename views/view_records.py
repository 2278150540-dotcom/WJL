import streamlit as st

from config import CATEGORIES
from database import get_available_months, get_records


def show():
    st.header("查看账目")

    # 筛选条件
    col1, col2 = st.columns(2)
    with col1:
        months = get_available_months()
        month_options = ["全部"] + months
        month_label = {
            m: m if m == "全部" else f"{m[:4]}年{m[5:]}月" for m in month_options
        }
        selected_label = st.selectbox(
            "月份",
            month_options,
            format_func=lambda m: month_label[m],
        )
        selected_month = None if selected_label == "全部" else selected_label

    with col2:
        selected_categories = st.multiselect(
            "分类（不选则显示全部）",
            CATEGORIES,
        )

    # 查询数据
    records = get_records(
        month=selected_month,
        categories=selected_categories if selected_categories else None,
    )

    st.text(f"共 {len(records)} 条记录")

    if records:
        # 转成展示用的字典列表
        rows = []
        for r in records:
            rows.append(
                {
                    "ID": r["id"],
                    "日期": r["date"],
                    "分类": r["category"],
                    "金额": f"¥{r['amount']:.2f}",
                    "备注": r["note"] or "-",
                }
            )
        st.dataframe(rows, use_container_width=True, hide_index=True)

        # 合计
        total = sum(r["amount"] for r in records)
        st.text(f"合计：¥{total:.2f}")
    else:
        st.info("暂无数据")
