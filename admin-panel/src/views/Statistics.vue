<script setup lang="ts">
import { ref } from 'vue'

const chartData = ref({
  labels: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'],
  userRegistrations: [12, 19, 15, 22, 18, 8, 6],
  activeUsers: [45, 52, 48, 60, 55, 35, 28]
})

const stats = ref({
  totalUsers: 156,
  newUsersThisWeek: 100,
  activeUsersRate: '78.5%',
  avgDailyRecords: 234
})
</script>

<template>
  <div class="statistics-page">
    <div class="stats-cards">
      <div class="stat-card">
        <div class="stat-card-header">
          <span class="stat-card-icon">👥</span>
          <span class="stat-card-label">总用户数</span>
        </div>
        <div class="stat-card-value">{{ stats.totalUsers }}</div>
        <div class="stat-card-trend">
          <span class="trend-up">↑ 12.5%</span> 较上周
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-card-header">
          <span class="stat-card-icon">🆕</span>
          <span class="stat-card-label">本周新增</span>
        </div>
        <div class="stat-card-value">{{ stats.newUsersThisWeek }}</div>
        <div class="stat-card-trend">
          <span class="trend-down">↓ 5.2%</span> 较上周
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-card-header">
          <span class="stat-card-icon">✨</span>
          <span class="stat-card-label">活跃率</span>
        </div>
        <div class="stat-card-value">{{ stats.activeUsersRate }}</div>
        <div class="stat-card-trend">
          <span class="trend-up">↑ 3.1%</span> 较上周
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-card-header">
          <span class="stat-card-icon">📝</span>
          <span class="stat-card-label">日均记录</span>
        </div>
        <div class="stat-card-value">{{ stats.avgDailyRecords }}</div>
        <div class="stat-card-trend">
          <span class="trend-up">↑ 8.7%</span> 较上周
        </div>
      </div>
    </div>

    <div class="chart-section">
      <div class="section-card">
        <h3 class="section-title">用户增长趋势</h3>
        <div class="chart-placeholder">
          <div class="chart-labels">
            <div v-for="(label, index) in chartData.labels" :key="label" class="chart-label">
              <span class="label-text">{{ label }}</span>
              <div class="chart-bars">
                <div class="bar-wrapper">
                  <div
                    class="bar bar-new"
                    :style="{ height: (chartData.userRegistrations[index] / 30 * 100) + '%' }"
                  ></div>
                  <span class="bar-value">{{ chartData.userRegistrations[index] }}</span>
                </div>
                <div class="bar-wrapper">
                  <div
                    class="bar bar-active"
                    :style="{ height: (chartData.activeUsers[index] / 80 * 100) + '%' }"
                  ></div>
                  <span class="bar-value">{{ chartData.activeUsers[index] }}</span>
                </div>
              </div>
            </div>
          </div>
          <div class="chart-legend">
            <div class="legend-item">
              <span class="legend-color legend-new"></span>
              <span class="legend-text">新增用户</span>
            </div>
            <div class="legend-item">
              <span class="legend-color legend-active"></span>
              <span class="legend-text">活跃用户</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="section-card">
      <h3 class="section-title">功能使用统计</h3>
      <div class="usage-grid">
        <div class="usage-item">
          <span class="usage-icon">🍽️</span>
          <span class="usage-name">饮食记录</span>
          <div class="usage-bar">
            <div class="usage-bar-fill" style="width: 85%"></div>
          </div>
          <span class="usage-value">85%</span>
        </div>
        <div class="usage-item">
          <span class="usage-icon">⚖️</span>
          <span class="usage-name">体重记录</span>
          <div class="usage-bar">
            <div class="usage-bar-fill" style="width: 62%"></div>
          </div>
          <span class="usage-value">62%</span>
        </div>
        <div class="usage-item">
          <span class="usage-icon">💧</span>
          <span class="usage-name">饮水量</span>
          <div class="usage-bar">
            <div class="usage-bar-fill" style="width: 73%"></div>
          </div>
          <span class="usage-value">73%</span>
        </div>
        <div class="usage-item">
          <span class="usage-icon">📊</span>
          <span class="usage-name">统计查看</span>
          <div class="usage-bar">
            <div class="usage-bar-fill" style="width: 45%"></div>
          </div>
          <span class="usage-value">45%</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.statistics-page {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  background-color: #fff;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.stat-card-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
}

.stat-card-icon {
  font-size: 20px;
}

.stat-card-label {
  font-size: 14px;
  color: #999;
}

.stat-card-value {
  font-size: 32px;
  font-weight: 600;
  color: #333;
  margin-bottom: 8px;
}

.stat-card-trend {
  font-size: 13px;
  color: #999;
}

.trend-up {
  color: #27ae60;
  font-weight: 500;
}

.trend-down {
  color: #e74c3c;
  font-weight: 500;
}

.chart-section {
  display: grid;
  grid-template-columns: 1fr;
  gap: 20px;
}

.section-card {
  background-color: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  padding: 20px;
}

.section-title {
  font-size: 16px;
  font-weight: 600;
  color: #333;
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 1px solid #f0f0f0;
}

.chart-placeholder {
  padding: 20px 0;
}

.chart-labels {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  height: 250px;
}

.chart-label {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.label-text {
  font-size: 12px;
  color: #999;
  margin-bottom: 10px;
}

.chart-bars {
  flex: 1;
  display: flex;
  gap: 8px;
  align-items: flex-end;
  width: 100%;
}

.bar-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-end;
  height: 100%;
}

.bar {
  width: 100%;
  border-radius: 4px 4px 0 0;
  transition: height 0.3s ease;
  min-height: 4px;
}

.bar-new {
  background: linear-gradient(to top, #3498db, #5dade2);
}

.bar-active {
  background: linear-gradient(to top, #27ae60, #58d68d);
}

.bar-value {
  font-size: 11px;
  color: #666;
  margin-top: 4px;
}

.chart-legend {
  display: flex;
  justify-content: center;
  gap: 32px;
  margin-top: 20px;
  padding-top: 16px;
  border-top: 1px solid #f0f0f0;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.legend-color {
  width: 12px;
  height: 12px;
  border-radius: 2px;
}

.legend-new {
  background-color: #3498db;
}

.legend-active {
  background-color: #27ae60;
}

.legend-text {
  font-size: 13px;
  color: #666;
}

.usage-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 24px;
}

.usage-item {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.usage-icon {
  font-size: 24px;
}

.usage-name {
  font-size: 14px;
  color: #333;
  min-width: 80px;
}

.usage-bar {
  flex: 1;
  min-width: 100px;
  height: 8px;
  background-color: #f0f0f0;
  border-radius: 4px;
  overflow: hidden;
}

.usage-bar-fill {
  height: 100%;
  background: linear-gradient(to right, #3498db, #27ae60);
  border-radius: 4px;
  transition: width 0.5s ease;
}

.usage-value {
  font-size: 14px;
  font-weight: 600;
  color: #333;
  min-width: 50px;
  text-align: right;
}
</style>
