import streamlit as st

from database import delete_record, get_record_by_id


def show():
    st.header("删除账目")

    record_id = st.number_input("输入要删除的记录 ID", min_value=1, step=1)

    if st.button("查询"):
        record = get_record_by_id(record_id)
        if record is None:
            st.error(f"未找到 ID 为 {record_id} 的记录")
        else:
            st.warning("确认删除以下记录？")
            st.text(
                f"ID: {record['id']}  |  "
                f"日期: {record['date']}  |  "
                f"分类: {record['category']}  |  "
                f"金额: ¥{record['amount']:.2f}  |  "
                f"备注: {record['note'] or '-'}"
            )

            if st.button("确认删除", type="primary"):
                delete_record(record_id)
                st.success(f"已删除 ID {record_id}")
                st.experimental_rerun()
