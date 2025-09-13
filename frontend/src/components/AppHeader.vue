<template>
  <div class="app-header">
    <el-menu
      :default-active="activeIndex"
      mode="horizontal"
      router
      class="menu"
    >
      <div class="logo-container">
        <router-link to="/" class="logo">
          <h1>热搜聚合</h1>
        </router-link>
      </div>
      
      <div class="menu-items">
        <el-menu-item index="/">首页</el-menu-item>
        <el-sub-menu index="platforms">
          <template #title>平台</template>
          <el-menu-item 
            v-for="platform in platforms" 
            :key="platform.code"
            :index="`/platform/${platform.code}`"
          >
            {{ platform.name }}
          </el-menu-item>
        </el-sub-menu>
        <el-menu-item index="/about">关于</el-menu-item>
      </div>
      
      <div class="right-section">
        <el-input
          v-model="searchKeyword"
          placeholder="搜索热搜"
          class="search-input"
          clearable
          @keyup.enter="handleSearch"
        >
          <template #suffix>
            <el-icon class="el-input__icon" @click="handleSearch">
              <el-icon-search />
            </el-icon>
          </template>
        </el-input>
      </div>
    </el-menu>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useHotSearchStore } from '../stores/hotSearch'
import { ElIconSearch } from 'element-plus/icons-vue'

const route = useRoute()
const router = useRouter()
const hotSearchStore = useHotSearchStore()

const searchKeyword = ref('')

const activeIndex = computed(() => {
  return route.path
})

const platforms = computed(() => {
  return hotSearchStore.platforms
})

function handleSearch() {
  if (!searchKeyword.value.trim()) return
  
  // 这里可以实现搜索功能，例如跳转到搜索结果页面
  // 或者在当前页面过滤热搜列表
  console.log('搜索关键词:', searchKeyword.value)
  
  // 示例：简单的前端过滤，实际项目中可能需要后端API支持
  // 这里仅作为示例，实际实现可能需要更复杂的逻辑
  searchKeyword.value = ''
}
</script>

<style scoped>
.app-header {
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.menu {
  display: flex;
  align-items: center;
  height: 60px;
  padding: 0 20px;
}

.logo-container {
  margin-right: 40px;
}

.logo {
  text-decoration: none;
  color: #409EFF;
}

.logo h1 {
  margin: 0;
  font-size: 24px;
}

.menu-items {
  flex: 1;
  display: flex;
}

.right-section {
  display: flex;
  align-items: center;
}

.search-input {
  width: 200px;
  margin-left: 20px;
}

@media (max-width: 768px) {
  .menu {
    flex-direction: column;
    height: auto;
    padding: 10px;
  }
  
  .logo-container {
    margin-right: 0;
    margin-bottom: 10px;
  }
  
  .menu-items {
    width: 100%;
    margin-bottom: 10px;
  }
  
  .right-section {
    width: 100%;
  }
  
  .search-input {
    width: 100%;
    margin-left: 0;
  }
}
</style>