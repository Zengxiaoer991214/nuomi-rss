<template>
  <div class="about-view">
    <el-container>
      <el-header>
        <app-header />
      </el-header>
      
      <el-main>
        <el-card class="about-card">
          <template #header>
            <div class="card-header">
              <h2>关于热搜聚合平台</h2>
            </div>
          </template>
          
          <div class="card-content">
            <h3>项目介绍</h3>
            <p>热搜聚合平台是一个集成了多个主流平台热搜榜单的聚合服务，旨在为用户提供一站式的热点信息浏览体验。</p>
            
            <h3>支持的平台</h3>
            <el-row :gutter="20" class="platform-list">
              <el-col :span="8" v-for="platform in platforms" :key="platform.code">
                <el-card shadow="hover" class="platform-card">
                  <h4>{{ platform.name }}</h4>
                  <p>{{ platform.description || '暂无描述' }}</p>
                  <el-button 
                    type="primary" 
                    size="small"
                    @click="goToPlatform(platform.code)"
                  >
                    查看热搜
                  </el-button>
                </el-card>
              </el-col>
            </el-row>
            
            <h3>技术栈</h3>
            <ul class="tech-stack">
              <li><strong>前端：</strong>Vue 3、Vite、Element Plus、Pinia、Vue Router</li>
              <li><strong>后端：</strong>Python、SQLAlchemy、异步爬虫</li>
              <li><strong>数据库：</strong>SQLite</li>
            </ul>
            
            <h3>更新日志</h3>
            <el-timeline>
              <el-timeline-item timestamp="2023年6月1日" placement="top">
                <el-card>
                  <h4>v1.0.0 正式版发布</h4>
                  <p>支持微博、知乎、百度三大平台热搜聚合</p>
                </el-card>
              </el-timeline-item>
              <el-timeline-item timestamp="2023年5月15日" placement="top">
                <el-card>
                  <h4>v0.9.0 Beta版本</h4>
                  <p>完成基础功能开发，进入测试阶段</p>
                </el-card>
              </el-timeline-item>
              <el-timeline-item timestamp="2023年5月1日" placement="top">
                <el-card>
                  <h4>v0.5.0 Alpha版本</h4>
                  <p>项目启动，开始基础架构搭建</p>
                </el-card>
              </el-timeline-item>
            </el-timeline>
            
            <h3>联系我们</h3>
            <p>如有问题或建议，请发送邮件至：<el-link type="primary" href="mailto:contact@example.com">contact@example.com</el-link></p>
          </div>
        </el-card>
      </el-main>
      
      <el-footer>
        <app-footer />
      </el-footer>
    </el-container>
  </div>
</template>

<script setup>
import { onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useHotSearchStore } from '../stores/hotSearch'
import AppHeader from '../components/AppHeader.vue'
import AppFooter from '../components/AppFooter.vue'

const router = useRouter()
const hotSearchStore = useHotSearchStore()

const platforms = computed(() => hotSearchStore.platforms)

onMounted(async () => {
  if (platforms.value.length === 0) {
    await hotSearchStore.fetchPlatforms()
  }
})

function goToPlatform(code) {
  router.push({ name: 'platform', params: { code } })
}
</script>

<style scoped>
.about-view {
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
  max-width: 1200px;
  margin: 0 auto;
}

.about-card {
  margin-bottom: 20px;
}

.card-header {
  text-align: center;
}

.card-content {
  padding: 20px 0;
}

.card-content h3 {
  margin-top: 30px;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px solid #ebeef5;
}

.card-content p {
  line-height: 1.6;
  font-size: 16px;
  margin-bottom: 15px;
}

.platform-list {
  margin: 20px 0;
}

.platform-card {
  height: 150px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  margin-bottom: 20px;
}

.platform-card h4 {
  margin-top: 0;
  margin-bottom: 10px;
}

.tech-stack {
  padding-left: 20px;
  line-height: 1.8;
}

.tech-stack li {
  margin-bottom: 10px;
}
</style>