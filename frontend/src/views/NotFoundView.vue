<template>
  <div class="not-found">
    <el-container>
      <el-header>
        <app-header />
      </el-header>
      
      <el-main>
        <el-result
          icon="error"
          title="404"
          sub-title="抱歉，您访问的页面不存在"
        >
          <template #extra>
            <el-button type="primary" @click="goHome">返回首页</el-button>
          </template>
        </el-result>
      </el-main>
      
      <el-footer>
        <app-footer />
      </el-footer>
    </el-container>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import AppHeader from '../components/AppHeader.vue'
import AppFooter from '../components/AppFooter.vue'

const router = useRouter()

function goHome() {
  router.push({ name: 'home' })
}
</script>

<style scoped>
.not-found {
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
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 60vh;
}
</style>