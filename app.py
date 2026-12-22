import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo dữ liệu và xử lý (Pandas)
data = {
    "Họ và tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 9.0, 6.5, 9.5, 7.0, 5.5, 8.5, 7.5, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.0, 9.0, 7.0, 6.0, 8.5, 6.5, 7.0, 9.0],
    "Cuối kỳ": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

def xep_loai(diem):
    if diem >= 8.5: return "Giỏi"
    elif diem >= 7.0: return "Khá"
    elif diem >= 5.0: return "Trung bình"
    else: return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 3. Hiển thị bảng điểm
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Hiển thị thống kê
st.subheader("Thống kê lớp học")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Sinh viên điểm cao nhất", f"{sv_max['Họ và tên']} ({sv_max['Tổng kết']})")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat}/{len(df)}")
    st.metric("Sinh viên điểm thấp nhất", f"{sv_min['Họ và tên']} ({sv_min['Tổng kết']})")

# 5. Selectbox chọn sinh viên
st.subheader("Tra cứu điểm theo sinh viên")
chon_sv = st.selectbox("Chọn một sinh viên:", df["Họ và tên"])
thong_tin = df[df["Họ và tên"] == chon_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", thong_tin["Chuyên cần"])
c2.metric("Giữa kỳ", thong_tin["Giữa kỳ"])
c3.metric("Cuối kỳ", thong_tin["Cuối kỳ"])
c4.metric("Tổng kết", thong_tin["Tổng kết"])
c5.metric("Xếp loại", thong_tin["Xếp loại"])

# 6. Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ và tên"], df["Tổng kết"], color="#4da6ff")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=13, fontweight="bold")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)

# 7. Thông tin người tạo ở cuối trang (cỡ chữ nhỏ)
st.divider()
st.caption("Người thực hiện: Lê Thị Anh Thư | MSSV: [Điền MSSV của bạn vào đây]")
