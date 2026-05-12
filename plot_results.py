import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

hours = list(range(24))
labels = [f"{h}h" for h in hours]

revenue = [28.69,26.18,24.94,27.03,32.46,37.59,30.19,26.59,25.61,25.95,
           26.10,25.52,25.78,26.59,27.73,27.50,29.86,28.24,26.91,27.74,
           27.39,27.54,28.43,29.67]

duration = [14.83,13.91,13.30,13.35,15.32,16.81,16.21,15.51,15.69,15.74,
            15.89,15.71,15.65,16.37,17.24,17.50,17.65,16.69,14.95,14.42,
            14.10,14.13,14.53,14.90]

trips = [77742,52765,36816,24258,16319,18371,40898,82963,116181,127728,
         137257,148864,162553,167850,180786,187031,187843,203872,210262,
         181789,157957,158847,141324,107612]

fig = plt.figure(figsize=(14, 10))
fig.suptitle("NYC Yellow Taxi — Phân tích theo khung giờ (Tháng 1/2024)", 
             fontsize=14, fontweight='bold', y=0.98)

gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.35)

# --- Biểu đồ 1: Doanh thu trung bình ---
ax1 = fig.add_subplot(gs[0, 0])
colors = ['#1565C0' if r == max(revenue) else '#90CAF9' for r in revenue]
bars = ax1.bar(hours, revenue, color=colors, edgecolor='white', linewidth=0.5)
ax1.set_title("Doanh thu trung bình theo giờ", fontsize=11, fontweight='bold')
ax1.set_xlabel("Giờ trong ngày")
ax1.set_ylabel("USD ($)")
ax1.set_xticks(hours)
ax1.set_xticklabels(labels, rotation=45, fontsize=8)
ax1.axhline(y=sum(revenue)/len(revenue), color='red', linestyle='--', 
            linewidth=1, label=f"TB: ${sum(revenue)/len(revenue):.2f}")
ax1.legend(fontsize=8)
# Đánh dấu giá trị cao nhất
max_idx = revenue.index(max(revenue))
ax1.annotate(f"${max(revenue):.2f}", xy=(max_idx, max(revenue)),
             xytext=(max_idx+1.5, max(revenue)+0.5),
             fontsize=8, color='#1565C0', fontweight='bold',
             arrowprops=dict(arrowstyle='->', color='#1565C0', lw=1))

# --- Biểu đồ 2: Thời gian di chuyển trung bình ---
ax2 = fig.add_subplot(gs[0, 1])
ax2.plot(hours, duration, color='#E65100', linewidth=2, marker='o', 
         markersize=4, label='Thời gian (phút)')
ax2.fill_between(hours, duration, alpha=0.15, color='#E65100')
ax2.set_title("Thời gian di chuyển TB theo giờ", fontsize=11, fontweight='bold')
ax2.set_xlabel("Giờ trong ngày")
ax2.set_ylabel("Phút")
ax2.set_xticks(hours)
ax2.set_xticklabels(labels, rotation=45, fontsize=8)
ax2.axhline(y=sum(duration)/len(duration), color='gray', linestyle='--',
            linewidth=1, label=f"TB: {sum(duration)/len(duration):.1f} phút")
ax2.legend(fontsize=8)

# --- Biểu đồ 3: Số lượng chuyến ---
ax3 = fig.add_subplot(gs[1, 0])
colors2 = ['#2E7D32' if t == max(trips) else '#A5D6A7' for t in trips]
ax3.bar(hours, [t/1000 for t in trips], color=colors2, edgecolor='white', linewidth=0.5)
ax3.set_title("Số lượng chuyến đi theo giờ", fontsize=11, fontweight='bold')
ax3.set_xlabel("Giờ trong ngày")
ax3.set_ylabel("Số chuyến (nghìn)")
ax3.set_xticks(hours)
ax3.set_xticklabels(labels, rotation=45, fontsize=8)
max_t = trips.index(max(trips))
ax3.annotate(f"{max(trips)//1000}k", xy=(max_t, max(trips)/1000),
             xytext=(max_t-2, max(trips)/1000+5),
             fontsize=8, color='#2E7D32', fontweight='bold',
             arrowprops=dict(arrowstyle='->', color='#2E7D32', lw=1))

# --- Biểu đồ 4: So sánh Pandas vs PySpark ---
ax4 = fig.add_subplot(gs[1, 1])
tools = ['Pandas\n(1 tháng)', 'PySpark\nlocal[*]\n(1 tháng)']
times = [0.94, 11.76]
bar_colors = ['#1565C0', '#E65100']
bars2 = ax4.bar(tools, times, color=bar_colors, width=0.4, edgecolor='white')
ax4.set_title("So sánh thời gian xử lý", fontsize=11, fontweight='bold')
ax4.set_ylabel("Giây (s)")
for bar, t in zip(bars2, times):
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
             f"{t}s", ha='center', fontsize=10, fontweight='bold')
ax4.set_ylim(0, 15)
ax4.annotate("Pandas nhanh hơn\n12.5x với dữ liệu nhỏ",
             xy=(0.5, 6), fontsize=9, color='gray', ha='center')

plt.savefig(r"C:\taxi_project\ketqua_phantich.png", dpi=150, 
            bbox_inches='tight', facecolor='white')
print("Đã lưu biểu đồ tại: C:\\taxi_project\\ketqua_phantich.png")
plt.show()