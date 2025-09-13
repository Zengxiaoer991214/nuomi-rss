/**
 * 格式化日期时间
 * @param {Date|string|number} date 日期对象、时间戳或日期字符串
 * @param {string} format 格式化模板，如 'YYYY-MM-DD HH:mm:ss'
 * @returns {string} 格式化后的日期字符串
 */
export function formatDate(date, format = 'YYYY-MM-DD HH:mm:ss') {
  if (!date) return ''
  
  const d = date instanceof Date ? date : new Date(date)
  
  if (isNaN(d.getTime())) return '无效日期'
  
  const padZero = num => String(num).padStart(2, '0')
  
  const formatMap = {
    YYYY: d.getFullYear(),
    MM: padZero(d.getMonth() + 1),
    DD: padZero(d.getDate()),
    HH: padZero(d.getHours()),
    mm: padZero(d.getMinutes()),
    ss: padZero(d.getSeconds()),
  }
  
  return format.replace(/YYYY|MM|DD|HH|mm|ss/g, match => formatMap[match])
}

/**
 * 格式化数字，添加千位分隔符
 * @param {number} num 要格式化的数字
 * @param {number} decimals 小数位数
 * @returns {string} 格式化后的数字字符串
 */
export function formatNumber(num, decimals = 0) {
  if (num === null || num === undefined) return ''
  
  return Number(num).toLocaleString('zh-CN', {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals
  })
}

/**
 * 格式化文件大小
 * @param {number} bytes 字节数
 * @param {number} decimals 小数位数
 * @returns {string} 格式化后的文件大小字符串
 */
export function formatFileSize(bytes, decimals = 2) {
  if (bytes === 0) return '0 Bytes'
  
  const k = 1024
  const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  
  return parseFloat((bytes / Math.pow(k, i)).toFixed(decimals)) + ' ' + sizes[i]
}

/**
 * 格式化热度值
 * @param {number} value 热度值
 * @returns {string} 格式化后的热度字符串
 */
export function formatHotValue(value) {
  if (!value && value !== 0) return ''
  
  if (value >= 100000000) {
    return (value / 100000000).toFixed(1) + '亿'
  } else if (value >= 10000) {
    return (value / 10000).toFixed(1) + '万'
  } else {
    return value.toString()
  }
}

/**
 * 获取相对时间描述
 * @param {Date|string|number} date 日期对象、时间戳或日期字符串
 * @returns {string} 相对时间描述，如"刚刚"、"5分钟前"等
 */
export function getRelativeTime(date) {
  if (!date) return ''
  
  const d = date instanceof Date ? date : new Date(date)
  
  if (isNaN(d.getTime())) return '无效日期'
  
  const now = new Date()
  const diff = now.getTime() - d.getTime()
  
  // 转换为秒
  const diffSeconds = Math.floor(diff / 1000)
  
  if (diffSeconds < 60) {
    return '刚刚'
  }
  
  // 转换为分钟
  const diffMinutes = Math.floor(diffSeconds / 60)
  
  if (diffMinutes < 60) {
    return `${diffMinutes}分钟前`
  }
  
  // 转换为小时
  const diffHours = Math.floor(diffMinutes / 60)
  
  if (diffHours < 24) {
    return `${diffHours}小时前`
  }
  
  // 转换为天
  const diffDays = Math.floor(diffHours / 24)
  
  if (diffDays < 30) {
    return `${diffDays}天前`
  }
  
  // 转换为月
  const diffMonths = Math.floor(diffDays / 30)
  
  if (diffMonths < 12) {
    return `${diffMonths}个月前`
  }
  
  // 转换为年
  const diffYears = Math.floor(diffMonths / 12)
  
  return `${diffYears}年前`
}

/**
 * 防抖函数
 * @param {Function} fn 要执行的函数
 * @param {number} delay 延迟时间，单位毫秒
 * @returns {Function} 防抖后的函数
 */
export function debounce(fn, delay = 300) {
  let timer = null
  
  return function(...args) {
    if (timer) clearTimeout(timer)
    
    timer = setTimeout(() => {
      fn.apply(this, args)
    }, delay)
  }
}

/**
 * 节流函数
 * @param {Function} fn 要执行的函数
 * @param {number} limit 限制时间，单位毫秒
 * @returns {Function} 节流后的函数
 */
export function throttle(fn, limit = 300) {
  let waiting = false
  
  return function(...args) {
    if (!waiting) {
      fn.apply(this, args)
      waiting = true
      setTimeout(() => {
        waiting = false
      }, limit)
    }
  }
}

/**
 * 深拷贝对象
 * @param {Object} obj 要拷贝的对象
 * @returns {Object} 拷贝后的新对象
 */
export function deepClone(obj) {
  if (obj === null || typeof obj !== 'object') {
    return obj
  }
  
  if (obj instanceof Date) {
    return new Date(obj.getTime())
  }
  
  if (obj instanceof Array) {
    return obj.map(item => deepClone(item))
  }
  
  if (obj instanceof Object) {
    const copy = {}
    Object.keys(obj).forEach(key => {
      copy[key] = deepClone(obj[key])
    })
    return copy
  }
  
  return obj
}

/**
 * 获取URL参数
 * @param {string} name 参数名
 * @param {string} url URL字符串，默认为当前页面URL
 * @returns {string|null} 参数值，如果不存在则返回null
 */
export function getUrlParam(name, url = window.location.href) {
  const reg = new RegExp('[?&]' + name + '=([^&#]*)', 'i')
  const match = url.match(reg)
  
  return match ? decodeURIComponent(match[1]) : null
}

/**
 * 生成随机字符串
 * @param {number} length 字符串长度
 * @returns {string} 随机字符串
 */
export function randomString(length = 8) {
  const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  let result = ''
  
  for (let i = 0; i < length; i++) {
    result += chars.charAt(Math.floor(Math.random() * chars.length))
  }
  
  return result
}

/**
 * 检查对象是否为空
 * @param {Object} obj 要检查的对象
 * @returns {boolean} 是否为空对象
 */
export function isEmptyObject(obj) {
  if (!obj || typeof obj !== 'object') return true
  return Object.keys(obj).length === 0
}