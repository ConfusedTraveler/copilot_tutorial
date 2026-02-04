import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ==================== 第一部分：生成天气历史数据 ====================
print("正在生成2015-2025年成都天气历史数据...")

# 生成日期范围（2015-01-01 到 2025-12-31）
start_date = datetime(2015, 1, 1)
end_date = datetime(2025, 12, 31)
date_range = pd.date_range(start=start_date, end=end_date, freq='D')

# 模拟成都的气温数据
# 成都气候特点：冬季（12-2月）5-10°C，春季（3-5月）15-20°C，
# 夏季（6-8月）25-30°C，秋季（9-11月）15-20°C
def generate_chengdu_temperature(date):
    """生成模拟成都的日平均气温"""
    # 基准温度：根据月份确定
    month = date.month
    
    # 月份对应的平均温度（成都气候）
    monthly_avg_temp = {
        1: 7, 2: 9, 3: 14, 4: 18, 5: 22,
        6: 25, 7: 27, 8: 27, 9: 23, 10: 18,
        11: 13, 12: 8
    }
    
    base_temp = monthly_avg_temp[month]
    
    # 添加年际变化趋势（模拟全球变暖，每年升温约0.05°C）
    year_effect = (date.year - 2015) * 0.05
    
    # 添加随机日波动（±3°C）
    daily_variation = np.random.normal(0, 2)
    
    # 添加周期性波动（模拟天气周期）
    day_of_year = date.timetuple().tm_yday
    periodic_variation = 2 * np.sin(2 * np.pi * day_of_year / 365.25)
    
    temperature = base_temp + year_effect + daily_variation + periodic_variation
    
    # 四舍五入到一位小数
    return round(temperature, 1)

# 生成温度数据
temperatures = [generate_chengdu_temperature(date) for date in date_range]

# 创建DataFrame
weather_data = pd.DataFrame({
    '日期': date_range,
    '日平均气温': temperatures
})

# 保存为Excel
excel_filename = 'weather_history_2015_2025.xlsx'
weather_data.to_excel(excel_filename, index=False, engine='openpyxl')
print(f"✓ 天气历史数据已保存到: {excel_filename}")
print(f"  数据范围: {date_range[0].date()} 至 {date_range[-1].date()}")
print(f"  总计: {len(weather_data)} 天")

# ==================== 第二部分：按周计算平均温度 ====================
print("\n正在按周计算平均温度...")

# 读取Excel数据
df = pd.read_excel(excel_filename, engine='openpyxl')
df['日期'] = pd.to_datetime(df['日期'])

# 添加年份和周数列（ISO周编号）
df['年份'] = df['日期'].dt.isocalendar().year
df['周数'] = df['日期'].dt.isocalendar().week

# 按年份和周数分组计算平均温度
weekly_avg = df.groupby(['年份', '周数'])['日平均气温'].mean().reset_index()
weekly_avg.columns = ['年份', '周数', '周平均温度']
weekly_avg['周平均温度'] = weekly_avg['周平均温度'].round(1)

# 保存为CSV
csv_filename = 'weekly_temperature.csv'
weekly_avg.to_csv(csv_filename, index=False, encoding='utf-8-sig')
print(f"✓ 周平均温度数据已保存到: {csv_filename}")
print(f"  数据行数: {len(weekly_avg)} 行")

# ==================== 第三部分：绘制趋势图 ====================
print("\n正在生成交互式图表...")

# 图表1：按照星期（周数）绘制趋势图
# 创建完整的时间序列（年份-周数组合）
weekly_avg['年周'] = weekly_avg['年份'].astype(str) + '-W' + weekly_avg['周数'].astype(str).str.zfill(2)
weekly_avg['日期标签'] = weekly_avg.apply(lambda x: f"{int(x['年份'])}年第{int(x['周数'])}周", axis=1)

fig1 = go.Figure()

fig1.add_trace(go.Scatter(
    x=list(range(len(weekly_avg))),
    y=weekly_avg['周平均温度'],
    mode='lines+markers',
    name='周平均温度',
    line=dict(color='rgb(31, 119, 180)', width=2),
    marker=dict(size=4),
    customdata=weekly_avg[['日期标签', '周平均温度']],
    hovertemplate='<b>%{customdata[0]}</b><br>平均温度: %{customdata[1]}°C<extra></extra>'
))

fig1.update_layout(
    title='2015-2025年成都周平均温度趋势图',
    xaxis_title='时间序列（周）',
    yaxis_title='温度 (°C)',
    hovermode='closest',
    template='plotly_white',
    height=600,
    font=dict(family="Microsoft YaHei, Arial", size=12)
)

# 保存图表1
html_filename1 = 'weekly_temperature_trend.html'
fig1.write_html(html_filename1)
print(f"✓ 周平均温度趋势图已保存到: {html_filename1}")

# 图表2：按照年份叠加显示（多年数据在一个图上）
print("\n正在生成多年叠加趋势图...")

fig2 = go.Figure()

# 为每个年份生成不同的颜色
colors = [
    '#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd',
    '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf', '#aec7e8'
]

# 按年份分组绘制
for idx, year in enumerate(sorted(weekly_avg['年份'].unique())):
    year_data = weekly_avg[weekly_avg['年份'] == year].copy()
    year_data = year_data.sort_values('周数')
    
    # 确保周数连续
    color = colors[idx % len(colors)]
    
    fig2.add_trace(go.Scatter(
        x=year_data['周数'],
        y=year_data['周平均温度'],
        mode='lines+markers',
        name=f'{int(year)}年',
        line=dict(color=color, width=2),
        marker=dict(size=5),
        customdata=[[int(year), int(week), temp] for week, temp in 
                    zip(year_data['周数'], year_data['周平均温度'])],
        hovertemplate='<b>%{customdata[0]}年第%{customdata[1]}周</b><br>平均温度: %{customdata[2]}°C<extra></extra>'
    ))

fig2.update_layout(
    title='2015-2025年成都各年度周平均温度对比图',
    xaxis_title='周数（1-52/53）',
    yaxis_title='温度 (°C)',
    hovermode='closest',
    template='plotly_white',
    height=700,
    font=dict(family="Microsoft YaHei, Arial", size=12),
    legend=dict(
        orientation="v",
        yanchor="top",
        y=1,
        xanchor="left",
        x=1.02
    )
)

# 设置x轴范围
fig2.update_xaxes(range=[0, 54])

# 保存图表2
html_filename2 = 'yearly_comparison.html'
fig2.write_html(html_filename2)
print(f"✓ 多年叠加对比图已保存到: {html_filename2}")

# ==================== 完成 ====================
print("\n" + "="*60)
print("所有任务已完成！生成的文件：")
print(f"  1. {excel_filename} - 原始天气数据（Excel）")
print(f"  2. {csv_filename} - 周平均温度数据（CSV）")
print(f"  3. {html_filename1} - 周平均温度趋势图（HTML）")
print(f"  4. {html_filename2} - 多年叠加对比图（HTML）")
print("="*60)
print("\n提示：双击HTML文件即可在浏览器中查看交互式图表")
