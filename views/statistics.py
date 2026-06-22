import pandas as pd
import streamlit as st

from database import get_available_months, get_statistics


def show():
    st.header("分类统计")

    # 月份筛选
    months = get_available_months()
    month_options = ["全部"] + months
    month_label = {
        m: m if m == "全部" else f"{m[:4]}年{m[5:]}月" for m in month_options
    }
    selected_label = st.selectbox(
        "月份",
        month_options,
        format_func=lambda m: month_label[m],
        key="stats_month",
    )
    selected_month = None if selected_label == "全部" else selected_label

    stats = get_statistics(month=selected_month)

    if not stats:
        st.info("暂无数据")
        return

    # 构建 DataFrame
    rows = []
    grand_total = sum(r["total"] for r in stats)
    for r in stats:
        rows.append(
            {
                "分类": r["category"],
                "笔数": r["count"],
                "合计": f"¥{r['total']:.2f}",
                "占比": f"{r['total'] / grand_total * 100:.1f}%",
            }
        )

    # 柱状图
    chart_data = pd.DataFrame(
        {"分类": [r["category"] for r in stats], "金额": [r["total"] for r in stats]}
    )
    st.bar_chart(chart_data, x="分类", y="金额")

    # 统计表
    st.dataframe(rows, use_container_width=True, hide_index=True)
    st.text(f"总计：¥{grand_total:.2f}")
