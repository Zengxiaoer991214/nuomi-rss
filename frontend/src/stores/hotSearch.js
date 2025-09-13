import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useHotSearchStore = defineStore('hotSearch', () => {
  // 状态
  const hotSearchList = ref([])
  const platforms = ref([])
  const currentPlatform = ref(null)
  const loading = ref(false)
  const error = ref(null)

  // 获取热搜列表
  async function fetchHotSearchList(platformCode = null) {
    loading.value = true
    error.value = null
    
    try {
      let url = '/api/v1/hot-searches'
      if (platformCode) {
        url += `?platform=${platformCode}`
        currentPlatform.value = platformCode
      } else {
        currentPlatform.value = null
      }
      
      const response = await axios.get(url)
      hotSearchList.value = response.data
    } catch (err) {
      console.error('获取热搜列表失败:', err)
      error.value = '获取热搜列表失败，请稍后重试'
    } finally {
      loading.value = false
    }
  }

  // 获取热搜详情
  async function fetchHotSearchDetail(id) {
    loading.value = true
    error.value = null
    
    try {
      const response = await axios.get(`/api/v1/hot-searches/${id}`)
      return response.data
    } catch (err) {
      console.error('获取热搜详情失败:', err)
      error.value = '获取热搜详情失败，请稍后重试'
      return null
    } finally {
      loading.value = false
    }
  }

  // 获取平台列表
  async function fetchPlatforms() {
    loading.value = true
    error.value = null
    
    try {
      const response = await axios.get('/api/v1/platforms')
      platforms.value = response.data
    } catch (err) {
      console.error('获取平台列表失败:', err)
      error.value = '获取平台列表失败，请稍后重试'
    } finally {
      loading.value = false
    }
  }

  return { 
    hotSearchList, 
    platforms, 
    currentPlatform,
    loading, 
    error, 
    fetchHotSearchList, 
    fetchHotSearchDetail, 
    fetchPlatforms 
  }
})