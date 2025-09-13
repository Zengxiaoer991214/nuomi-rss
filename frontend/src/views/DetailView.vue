<template>
  <div class="detail-view">
    <el-container>
      <el-header>
        <app-header />
      </el-header>
      
      <el-main>
        <el-card v-if="hotSearch" class="detail-card">
          <template #header>
            <div class="card-header">
              <h2>{{ hotSearch.title }}</h2>
              <div class="meta-info">
                <el-tag size="small">{{ hotSearch.platform_name }}</el-tag>
                <span class="time">{{ formatTime(hotSearch.created_at) }}</span>
                <span class="hot-value">热度: {{ hotSearch.hot_value }}</span>
              </div>
            </div>
          </template>
          
          <div class="card-content">
            <p class="description" v-if="hotSearch.description">{{ hotSearch.description }}</p>
            
            <div class="link-section">
              <h3>原文链接</h3>
              <el-link :href="hotSearch.url" target="_blank" type="primary">
                {{ hotSearch.url }}
                <el-icon class="el-icon--right"><el-icon-link /></el-icon>
              </el-link>
            </div>
            
            <div class="rank-info">
              <h3>排名信息</h3>
              <p>当前排名: {{ hotSearch.rank }}</p>
              <p v-if="hotSearch.previous_rank">上次排名: {{ hotSearch.previous_rank }}</p>
              <p v-if="hotSearch.rank_change">
                排名变化: 
                <span :class="getRankChangeClass(hotSearch.rank_change)">
                  {{ formatRankChange(hotSearch.rank_change) }}
                </span>
              </p>
            </div>
          </div>
        </el-card>
        
        <el-empty v-else-if="!loading" description="未找到热搜信息" />
        
        <div v-else class="loading-container">
          <el-skeleton :rows="10" animated />
        </div>
        
        <el-button @click="goBack" class="back-button">
          <el-icon><el-icon-back /></el-icon> 返回
        </el-button>
      </el-main>
      
      <el-footer>
        <app-footer />
      </el-footer>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useHotSearchStore } from '../stores/hotSearch'
import { ElIcon, ElIconLink, ElIconBack } from 'element-plus/icons-vue'
import AppHeader from '../components/AppHeader.vue'
import AppFooter from '../components/AppFooter.vue'

const route = useRoute()
const router = useRouter()
const hotSearchStore = useHotSearchStore()

const hotSearch = ref(null)
const loading = ref(true)

onMounted(async () => {
  const id = route.params.id
  if (id) {
    hotSearch.value = await hotSearchStore.fetchHotSearchDetail(id)
  }
  loading.value = false
})

function formatTime(timestamp) {
  if (!timestamp) return ''
  const date = new Date(timestamp)
  return date.toLocaleString('zh-CN')
}

function formatRankChange(change) {
  if (change > 0) {
    return `上升 ${change} 位`
  } else if (change < 0) {
    return `下降 ${Math.abs(change)} 位`
  } else {
    return '持平'
  }
}

function getRankChangeClass(change) {
  if (change > 0) {
    return 'rank-up'
  } else if (change < 0) {
    return 'rank-down'
  } else {
    return 'rank-same'
  }
}

function goBack() {
  router.back()
}
</script>

<style scoped>
.detail-view {
  min-height: 100vh;
}

.el-header {
  padding: 0;
  height: auto;
}

.el-footer {
  padding: 20px 0;
}

.el-main {
  padding: 20px;
  max-width: 1000px;
  margin: 0 auto;
}

.detail-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.meta-info {
  display: flex;
  align-items: center;
  gap: 15px;
  color: #909399;
  font-size: 14px;
}

.card-content {
  padding: 10px 0;
}

.description {
  margin-bottom: 20px;
  line-height: 1.6;
  font-size: 16px;
}

.link-section, .rank-info {
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #ebeef5;
}

.rank-up {
  color: #67c23a;
}

.rank-down {
  color: #f56c6c;
}

.rank-same {
  color: #909399;
}

.loading-container {
  padding: 20px;
}

.back-button {
  margin-top: 20px;
}
</style>