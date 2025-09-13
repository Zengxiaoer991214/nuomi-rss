<template>
  <div class="platform-view">
    <el-container>
      <el-header>
        <app-header />
      </el-header>
      
      <el-main>
        <el-row :gutter="20">
          <el-col :span="4">
            <platform-list />
          </el-col>
          
          <el-col :span="20">
            <div class="platform-header" v-if="currentPlatform">
              <h2>{{ getPlatformName() }} 热搜榜</h2>
            </div>
            
            <hot-search-list />
          </el-col>
        </el-row>
      </el-main>
      
      <el-footer>
        <app-footer />
      </el-footer>
    </el-container>
  </div>
</template>

<script setup>
import { onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { useHotSearchStore } from '../stores/hotSearch'
import AppHeader from '../components/AppHeader.vue'
import AppFooter from '../components/AppFooter.vue'
import PlatformList from '../components/PlatformList.vue'
import HotSearchList from '../components/HotSearchList.vue'

const route = useRoute()
const hotSearchStore = useHotSearchStore()

const platformCode = computed(() => route.params.code)
const currentPlatform = computed(() => {
  return hotSearchStore.platforms.find(p => p.code === platformCode.value)
})

function getPlatformName() {
  return currentPlatform.value?.name || platformCode.value
}

onMounted(async () => {
  // 获取平台列表
  await hotSearchStore.fetchPlatforms()
  
  // 获取指定平台的热搜列表
  await hotSearchStore.fetchHotSearchList(platformCode.value)
})
</script>

<style scoped>
.platform-view {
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
}

.platform-header {
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid #eee;
}
</style>