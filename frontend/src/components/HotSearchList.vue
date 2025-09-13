<template>
  <div class="hot-search-list">
    <div class="list-header">
      <h3 class="title">
        {{ currentPlatform ? `${getPlatformName()} 热搜榜` : '全部热搜' }}
      </h3>
      
      <div class="actions">
        <el-button-group>
          <el-tooltip content="刷新数据">
            <el-button @click="refreshData" :loading="loading">
              <el-icon><el-icon-refresh /></el-icon>
            </el-button>
          </el-tooltip>
          
          <el-tooltip content="切换视图">
            <el-button @click="toggleViewMode">
              <el-icon v-if="viewMode === 'card'"><el-icon-list /></el-icon>
              <el-icon v-else><el-icon-grid /></el-icon>
            </el-button>
          </el-tooltip>
        </el-button-group>
      </div>
    </div>
    
    <div v-if="loading" class="loading-container">
      <el-skeleton :rows="10" animated />
    </div>
    
    <div v-else-if="error" class="error-container">
      <el-alert
        :title="error"
        type="error"
        show-icon
      />
      <el-button @click="refreshData" class="retry-button">
        重试
      </el-button>
    </div>
    
    <div v-else-if="hotSearchList.length === 0" class="empty-container">
      <el-empty description="暂无热搜数据" />
    </div>
    
    <div v-else>
      <!-- 卡片视图 -->
      <div v-if="viewMode === 'card'" class="card-view">
        <el-row :gutter="20">
          <el-col 
            v-for="item in hotSearchList" 
            :key="item.id"
            :xs="24"
            :sm="12"
            :md="8"
            :lg="6"
            :xl="4"
          >
            <el-card 
              class="hot-search-card"
              shadow="hover"
              @click="viewDetail(item.id)"
            >
              <div class="card-rank" :class="getRankClass(item.rank)">
                {{ item.rank }}
              </div>
              
              <div class="card-content">
                <h4 class="card-title" :title="item.title">{{ item.title }}</h4>
                
                <div class="card-meta">
                  <el-tag size="small" class="platform-tag">
                    {{ item.platform_name }}
                  </el-tag>
                  
                  <span class="hot-value">
                    <el-icon><el-icon-hot /></el-icon>
                    {{ formatHotValue(item.hot_value) }}
                  </span>
                </div>
                
                <div v-if="item.rank_change !== 0" class="rank-change">
                  <el-icon v-if="item.rank_change > 0" class="up">
                    <el-icon-top />
                  </el-icon>
                  <el-icon v-else class="down">
                    <el-icon-bottom />
                  </el-icon>
                  {{ Math.abs(item.rank_change) }}
                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
      
      <!-- 列表视图 -->
      <div v-else class="list-view">
        <el-table
          :data="hotSearchList"
          style="width: 100%"
          @row-click="row => viewDetail(row.id)"
        >
          <el-table-column prop="rank" label="排名" width="80">
            <template #default="{ row }">
              <span :class="getRankClass(row.rank)">{{ row.rank }}</span>
            </template>
          </el-table-column>
          
          <el-table-column prop="title" label="标题">
            <template #default="{ row }">
              <div class="title-cell">
                <span class="title-text">{{ row.title }}</span>
                <span v-if="row.rank_change !== 0" class="rank-change-small">
                  <el-icon v-if="row.rank_change > 0" class="up">
                    <el-icon-top />
                  </el-icon>
                  <el-icon v-else class="down">
                    <el-icon-bottom />
                  </el-icon>
                  {{ Math.abs(row.rank_change) }}
                </span>
              </div>
            </template>
          </el-table-column>
          
          <el-table-column prop="platform_name" label="平台" width="100">
            <template #default="{ row }">
              <el-tag size="small">{{ row.platform_name }}</el-tag>
            </template>
          </el-table-column>
          
          <el-table-column prop="hot_value" label="热度" width="120">
            <template #default="{ row }">
              <span class="hot-value-cell">
                <el-icon><el-icon-hot /></el-icon>
                {{ formatHotValue(row.hot_value) }}
              </span>
            </template>
          </el-table-column>
          
          <el-table-column label="操作" width="80">
            <template #default="{ row }">
              <el-button 
                link 
                type="primary" 
                @click.stop="viewDetail(row.id)"
              >
                详情
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useHotSearchStore } from '../stores/hotSearch'
import { 
  ElIconRefresh, 
  ElIconList, 
  ElIconGrid, 
  ElIconTop, 
  ElIconBottom 
} from 'element-plus/icons-vue'

// 创建一个自定义热度图标组件
const ElIconHot = {
  name: 'ElIconHot',
  render() {
    return (
      <svg viewBox="0 0 1024 1024" width="1em" height="1em">
        <path 
          fill="currentColor" 
          d="M512 814.08c-171.84 0-307.2-135.36-307.2-307.2 0-98.56 51.2-186.88 102.4-271.36 7.68-12.8 15.36-30.72 23.04-43.52 7.68-17.92 33.28-17.92 40.96 0 25.6 61.44 64 156.16 133.12 168.96 0 0-43.52-168.96-43.52-186.88 0-15.36 15.36-30.72 30.72-23.04 84.48 38.4 186.88 142.08 186.88 355.84 0 0 51.2-5.12 76.8-30.72 5.12-5.12 17.92-5.12 23.04 0 5.12 5.12 5.12 12.8 5.12 17.92-15.36 138.24-135.36 320-271.36 320z"
        />
      </svg>
    )
  }
}

const router = useRouter()
const route = useRoute()
const hotSearchStore = useHotSearchStore()

// 状态
const viewMode = ref('card') // 'card' 或 'list'

// 计算属性
const hotSearchList = computed(() => hotSearchStore.hotSearchList)
const loading = computed(() => hotSearchStore.loading)
const error = computed(() => hotSearchStore.error)
const currentPlatform = computed(() => hotSearchStore.currentPlatform)

// 监听路由变化，更新数据
watch(
  () => route.params.code,
  (newCode) => {
    if (newCode) {
      hotSearchStore.fetchHotSearchList(newCode)
    } else if (route.name === 'home') {
      hotSearchStore.fetchHotSearchList()
    }
  }
)

// 获取平台名称
function getPlatformName() {
  const platform = hotSearchStore.platforms.find(p => p.code === currentPlatform.value)
  return platform ? platform.name : currentPlatform.value
}

// 格式化热度值
function formatHotValue(value) {
  if (!value) return '0'
  
  if (value >= 100000000) {
    return (value / 100000000).toFixed(1) + '亿'
  } else if (value >= 10000) {
    return (value / 10000).toFixed(1) + '万'
  } else {
    return value.toString()
  }
}

// 获取排名样式
function getRankClass(rank) {
  if (rank === 1) return 'rank-1'
  if (rank === 2) return 'rank-2'
  if (rank === 3) return 'rank-3'
  return ''
}

// 刷新数据
function refreshData() {
  if (currentPlatform.value) {
    hotSearchStore.fetchHotSearchList(currentPlatform.value)
  } else {
    hotSearchStore.fetchHotSearchList()
  }
}

// 切换视图模式
function toggleViewMode() {
  viewMode.value = viewMode.value === 'card' ? 'list' : 'card'
}

// 查看详情
function viewDetail(id) {
  router.push({ name: 'detail', params: { id } })
}

// 组件挂载时获取数据
onMounted(() => {
  if (route.params.code) {
    hotSearchStore.fetchHotSearchList(route.params.code)
  } else {
    hotSearchStore.fetchHotSearchList()
  }
})
</script>

<style scoped>
.hot-search-list {
  background-color: #fff;
  border-radius: 4px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  padding: 15px;
}

.list-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid #ebeef5;
}

.title {
  margin: 0;
  font-size: 18px;
  color: #303133;
}

.loading-container,
.error-container,
.empty-container {
  padding: 20px 0;
  text-align: center;
}

.retry-button {
  margin-top: 15px;
}

/* 卡片视图样式 */
.card-view {
  margin-bottom: 20px;
}

.hot-search-card {
  position: relative;
  margin-bottom: 20px;
  cursor: pointer;
  transition: transform 0.3s;
  height: 120px;
  overflow: hidden;
}

.hot-search-card:hover {
  transform: translateY(-5px);
}

.card-rank {
  position: absolute;
  top: 10px;
  left: 10px;
  width: 24px;
  height: 24px;
  line-height: 24px;
  text-align: center;
  border-radius: 50%;
  background-color: #909399;
  color: #fff;
  font-weight: bold;
}

.rank-1 {
  background-color: #f56c6c;
}

.rank-2 {
  background-color: #e6a23c;
}

.rank-3 {
  background-color: #409eff;
}

.card-content {
  padding-left: 30px;
  padding-top: 5px;
}

.card-title {
  margin-top: 5px;
  margin-bottom: 10px;
  font-size: 16px;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.card-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 10px;
  color: #909399;
  font-size: 12px;
}

.hot-value {
  display: flex;
  align-items: center;
  gap: 5px;
}

.rank-change {
  position: absolute;
  bottom: 10px;
  right: 10px;
  display: flex;
  align-items: center;
  font-size: 12px;
}

.up {
  color: #67c23a;
}

.down {
  color: #f56c6c;
}

/* 列表视图样式 */
.title-cell {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.title-text {
  flex: 1;
}

.rank-change-small {
  display: flex;
  align-items: center;
  font-size: 12px;
  margin-left: 10px;
}

.hot-value-cell {
  display: flex;
  align-items: center;
  gap: 5px;
}

@media (max-width: 768px) {
  .list-header {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .actions {
    margin-top: 10px;
  }
}
</style>