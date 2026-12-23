import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. TẠO GIAO DIỆN
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm và xếp loại sinh viên")

# 2. TẠO BẢNG ĐIỂM BAN ĐẦU
data = {
    "Ho_ten": ["Anh", "Bình", "Chi", "Đức", "Hà",
               "Lan", "Minh", "Nhi", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 8.5, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giua_ky": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky": [7.8, 8.3, 6.2, 9.2, 7.1, 6.0, 8.6, 7.0, 7.3, 9.4]
}

df = pd.DataFrame(data)

# 3. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2 +
    df["Giua_ky"] * 0.3 +
    df["Cuoi_ky"] * 0.5
)

# 4. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. HIỂN THỊ BẢNG ĐIỂM
st.subheader("1. Bảng điểm tổng kết và xếp loại")
st.dataframe(df, use_container_width=True)

# 6. THỐNG KÊ KẾT QUẢ
st.subheader("2. Thống kê kết quả học tập")

diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Điểm trung bình", f"{diem_trung_binh:.2f}")
col2.metric("Điểm cao nhất", f"{sinh_vien_cao_nhat['Tong_ket']:.2f}")
col3.metric("Điểm thấp nhất", f"{sinh_vien_thap_nhat['Tong_ket']:.2f}")

st.write("**Sinh viên có điểm cao nhất:**",
         sinh_vien_cao_nhat["Ho_ten"])

st.write("**Sinh viên có điểm thấp nhất:**",
         sinh_vien_thap_nhat["Ho_ten"])

st.write("**Số sinh viên đạt (từ 5 điểm):**",
         so_sinh_vien_dat)

# 7. TRA CỨU ĐIỂM SINH VIÊN
st.subheader("3. Tra cứu thông tin sinh viên")

ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"])

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("**Họ tên:**", sv["Ho_ten"])
st.write("**Điểm chuyên cần:**", sv["Chuyen_can"])
st.write("**Điểm giữa kỳ:**", sv["Giua_ky"])
st.write("**Điểm cuối kỳ:**", sv["Cuoi_ky"])
st.write("**Điểm tổng kết:**", f"{sv['Tong_ket']:.2f}")
st.write("**Xếp loại:**", sv["Xep_loai"])

# 8. TRỰC QUAN HÓA ĐIỂM
st.subheader("4. Biểu đồ điểm tổng kết sinh viên")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết sinh viên")
ax.set_xlabel("Họ tên")
ax.set_ylabel("Điểm tổng kết")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 9. THÔNG TIN NGƯỜI TẠO
st.markdown("---")
st.caption("Người tạo: [NGUYỄN THỊ THANH NHƯ] - MSSV: [051308009448]")
