<template>
  <div class="platform-list">
    <h3 class="title">热搜平台</h3>
    
    <el-skeleton :rows="5" animated v-if="loading" />
    
    <template v-else>
      <el-menu
        :default-active="activePlatform"
        class="platform-menu"
        @select="handleSelect"
      >
        <el-menu-item index="all">
          <el-icon><el-icon-menu /></el-icon>
          <span>全部平台</span>
        </el-menu-item>
        
        <el-menu-item 
          v-for="platform in platforms" 
          :key="platform.code"
          :index="platform.code"
        >
          <el-icon><el-icon-platform /></el-icon>
          <span>{{ platform.name }}</span>
        </el-menu-item>
      </el-menu>
    </template>
    
    <div v-if="error" class="error-message">
      <el-alert
        :title="error"
        type="error"
        show-icon
      />
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useHotSearchStore } from '../stores/hotSearch'
import { ElIconMenu } from 'element-plus/icons-vue'

// 创建一个自定义图标组件
const ElIconPlatform = {
  name: 'ElIconPlatform',
  render() {
    return (
      <svg viewBox="0 0 1024 1024" width="1em" height="1em">
        <path 
          fill="currentColor" 
          d="M512 128C300.8 128 128 300.8 128 512s172.8 384 384 384 384-172.8 384-384S723.2 128 512 128z m0 85.333333c66.133333 0 128 23.466667 179.2 59.733334L273.066667 691.2C236.8 640 213.333333 578.133333 213.333333 512 213.333333 349.866667 349.866667 213.333333 512 213.333333z m0 682.666667c-66.133333 0-128-23.466667-179.2-59.733333l418.133333-418.133334C787.2 469.333333 810.666667 531.2 810.666667 597.333333c0 162.133333-136.533333 298.666667-298.666667 298.666667z"
        />
      </svg>
    )
  }
}

const router = useRouter()
const hotSearchStore = useHotSearchStore()

const platforms = computed(() => hotSearchStore.platforms)
const loading = computed(() => hotSearchStore.loading)
const error = computed(() => hotSearchStore.error)
const activePlatform = computed(() => {
  return hotSearchStore.currentPlatform || 'all'
})

function handleSelect(key) {
  if (key === 'all') {
    router.push({ name: 'home' })
  } else {
    router.push({ name: 'platform', params: { code: key } })
  }
}
</script>

<style scoped>
.platform-list {
  background-color: #fff;
  border-radius: 4px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  padding: 15px;
}

.title {
  margin-top: 0;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px solid #ebeef5;
  font-size: 18px;
  color: #303133;
}

.platform-menu {
  border-right: none;
}

.error-message {
  margin-top: 15px;
}
</style>