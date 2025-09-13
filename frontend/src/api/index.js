import axios from 'axios'

// 创建axios实例
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
api.interceptors.request.use(
  config => {
    // 可以在这里添加认证信息等
    return config
  },
  error => {
    console.error('请求错误:', error)
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => {
    // 直接返回响应数据
    return response.data
  },
  error => {
    // 处理响应错误
    if (error.response) {
      // 服务器返回错误状态码
      console.error('响应错误:', error.response.status, error.response.data)
      
      // 可以根据不同的状态码进行不同的处理
      switch (error.response.status) {
        case 401:
          // 未授权处理
          break
        case 404:
          // 资源不存在处理
          break
        case 500:
          // 服务器错误处理
          break
        default:
          // 其他错误处理
          break
      }
    } else if (error.request) {
      // 请求发出但没有收到响应
      console.error('网络错误，未收到响应:', error.request)
    } else {
      // 请求配置出错
      console.error('请求配置错误:', error.message)
    }
    
    return Promise.reject(error)
  }
)

// API接口
export default {
  // 平台相关接口
  platforms: {
    // 获取所有平台
    getAll() {
      return api.get('/platforms')
    },
    
    // 获取单个平台
    getOne(code) {
      return api.get(`/platforms/${code}`)
    }
  },
  
  // 热搜相关接口
  hotSearches: {
    // 获取热搜列表，可选平台参数
    getList(platformCode = null) {
      const params = platformCode ? { platform: platformCode } : {}
      return api.get('/hot-searches', { params })
    },
    
    // 获取热搜详情
    getDetail(id) {
      return api.get(`/hot-searches/${id}`)
    },
    
    // 搜索热搜
    search(keyword) {
      return api.get('/hot-searches/search', { params: { keyword } })
    }
  },
  
  // 统计相关接口
  statistics: {
    // 获取热搜趋势
    getTrends(platformCode = null, days = 7) {
      const params = { days }
      if (platformCode) {
        params.platform = platformCode
      }
      return api.get('/statistics/trends', { params })
    }
  }
}