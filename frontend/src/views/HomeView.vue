<template>
  <div class="home">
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
import { onMounted } from 'vue'
import { useHotSearchStore } from '../stores/hotSearch'
import AppHeader from '../components/AppHeader.vue'
import AppFooter from '../components/AppFooter.vue'
import PlatformList from '../components/PlatformList.vue'
import HotSearchList from '../components/HotSearchList.vue'

const hotSearchStore = useHotSearchStore()

onMounted(async () => {
  // 获取平台列表
  await hotSearchStore.fetchPlatforms()
  
  // 获取热搜列表
  await hotSearchStore.fetchHotSearchList()
})
</script>

<style scoped>
.home {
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
</style>