<template>
  <div class="app-footer">
    <div class="footer-content">
      <p class="copyright">&copy; {{ currentYear }} 热搜聚合平台 版权所有</p>
      <div class="links">
        <router-link to="/about">关于我们</router-link>
        <span class="divider">|</span>
        <a href="#" @click.prevent="showPrivacyPolicy">隐私政策</a>
        <span class="divider">|</span>
        <a href="#" @click.prevent="showTerms">使用条款</a>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { ElMessageBox } from 'element-plus'

const currentYear = computed(() => new Date().getFullYear())

function showPrivacyPolicy() {
  ElMessageBox.alert(
    '本平台尊重并保护用户隐私。我们不会收集用户个人信息，仅使用必要的cookies来提升用户体验。' +
    '我们不会向任何第三方分享用户数据。如有任何疑问，请联系我们。',
    '隐私政策',
    {
      confirmButtonText: '我知道了',
      center: true
    }
  )
}

function showTerms() {
  ElMessageBox.alert(
    '欢迎使用热搜聚合平台。使用本平台即表示您同意遵守我们的使用条款。' +
    '本平台提供的内容仅供参考，我们不对内容的准确性、完整性或实用性做任何保证。' +
    '用户不得将本平台用于任何非法目的，不得干扰平台正常运行。',
    '使用条款',
    {
      confirmButtonText: '我同意',
      center: true
    }
  )
}
</script>

<style scoped>
.app-footer {
  background-color: #f5f7fa;
  padding: 20px;
  text-align: center;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
}

.copyright {
  margin-bottom: 10px;
  color: #606266;
}

.links {
  display: flex;
  justify-content: center;
  gap: 5px;
}

.links a {
  color: #409EFF;
  text-decoration: none;
}

.links a:hover {
  text-decoration: underline;
}

.divider {
  color: #dcdfe6;
}

@media (max-width: 768px) {
  .links {
    flex-direction: column;
    gap: 10px;
  }
  
  .divider {
    display: none;
  }
}
</style>