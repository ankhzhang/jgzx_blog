<template>
  <div class="login-container">
    <div class="login-wrapper">
      <div class="login-left">
        <div class="brand">
          <h1><span>双创/学科竞赛</span><span>项目交流平台</span></h1>
          <p>教产学三方协同平台</p>
        </div>
        <div class="features">
          <div class="feature-item">
            <el-icon><User /></el-icon>
            <span>学生/教师身份支持</span>
          </div>
          <div class="feature-item">
            <el-icon><Document /></el-icon>
            <span>项目发布与管理</span>
          </div>
          <div class="feature-item">
            <el-icon><ChatDotRound /></el-icon>
            <span>实时交流互动</span>
          </div>
        </div>
      </div>

      <div class="login-right">
        <el-card class="login-card" shadow="never">
          <template #header>
            <div class="login-header">
              <h2>登录账号</h2>
              <p class="subtitle">使用学号/工号登录</p>
            </div>
          </template>

          <nav class="auth-nav" aria-label="账号入口">
            <router-link to="/login" aria-current="page">登录</router-link>
            <router-link to="/register">注册</router-link>
          </nav>

          <el-form
            ref="loginFormRef"
            :model="loginForm"
            :rules="loginRules"
            label-position="top"
            @submit.prevent="handleLogin"
          >
            <el-form-item prop="username" label="学号/工号">
              <el-input
                v-model="loginForm.username"
                placeholder="学号/工号"
                size="large"
                :prefix-icon="User"
                autocomplete="username"
                clearable
              />
            </el-form-item>

            <el-form-item prop="password" label="密码">
              <el-input
                v-model="loginForm.password"
                type="password"
                placeholder="密码"
                size="large"
                :prefix-icon="Lock"
                autocomplete="current-password"
                show-password
                clearable
              />
            </el-form-item>

            <div class="login-options">
              <el-checkbox v-model="rememberMe">记住我</el-checkbox>
            </div>

            <el-form-item>
              <el-button
                type="primary"
                size="large"
                :loading="authStore.isLoading"
                native-type="submit"
                class="login-button"
              >
                登录
              </el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, Lock, Document, ChatDotRound } from '@element-plus/icons-vue'
import type { FormInstance, FormRules } from 'element-plus'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const loginFormRef = ref<FormInstance>()
const rememberMe = ref(false)

const loginForm = reactive({
  username: '',
  password: ''
})

const loginRules: FormRules = {
  username: [
    { required: true, message: '请输入学号/工号', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
  ]
}

onMounted(() => {
  const savedUsername = localStorage.getItem('remembered_username')
  if (savedUsername) {
    loginForm.username = savedUsername
    rememberMe.value = true
  }
})

const handleLogin = async () => {
  if (!loginFormRef.value) return

  try {
    await loginFormRef.value.validate()

    const result = await authStore.login(loginForm)

    if (result.success) {
      if (rememberMe.value) {
        localStorage.setItem('remembered_username', loginForm.username)
      } else {
        localStorage.removeItem('remembered_username')
      }

      ElMessage.success('登录成功')

      const redirect = router.currentRoute.value.query.redirect as string
      router.push(redirect || '/')
    }
  } catch (error) {
    console.error('登录失败:', error)
  }
}
</script>

<style scoped>
.login-container {
  display: grid;
  min-height: 100vh;
  min-height: 100dvh;
  background: #edf2ff url('@/assets/login-campus-background.png') left bottom / cover no-repeat;
  color: #233d66;
}

.login-wrapper {
  display: grid;
  grid-template-columns: minmax(0, 1.18fr) minmax(0, 1fr);
  align-items: center;
  width: min(100%, 1440px);
  min-height: 100%;
  margin-inline: auto;
  padding: clamp(24px, 6vw, 96px);
}

.login-left {
  align-self: start;
  padding-top: clamp(8px, 3vh, 32px);
}

.brand h1 {
  display: grid;
  gap: 4px;
  margin: 0;
  font-size: clamp(32px, 4.5vw, 60px);
  font-weight: 750;
  line-height: 1.18;
}

.brand p {
  margin: 16px 0 0;
  color: #4e6790;
  font-size: clamp(15px, 1.5vw, 20px);
  letter-spacing: 0.12em;
}

.features {
  display: grid;
  gap: 12px;
  margin-top: 24px;
}

.feature-item {
  display: flex;
  align-items: center;
  gap: 12px;
  color: #405c85;
  font-size: 14px;
}

.feature-item .el-icon {
  width: 32px;
  height: 32px;
  border-radius: 9px;
  color: #365f9b;
  background: #d9e7fb;
  font-size: 17px;
}

.login-right {
  display: grid;
  justify-items: end;
  min-width: 0;
  --el-color-primary: #426ac0;
}

.login-card {
  width: min(100%, 430px);
  padding: clamp(22px, 3.2vw, 42px);
  border: 1px solid #fff;
  border-radius: 26px;
  background: #ffffffed;
  box-shadow: 0 18px 52px #42548422;
}

.login-card :deep(.el-card__header),
.login-card :deep(.el-card__body) {
  padding: 0;
  border: 0;
}

.login-header {
  text-align: center;
}

.login-header h2 {
  margin: 0;
  font-size: 30px;
  font-weight: 700;
}

.subtitle {
  margin: 6px 0 18px;
  color: #52647a;
  font-size: 14px;
}

.auth-nav {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  margin-bottom: 20px;
  border-bottom: 1px solid #e4eaf5;
  text-align: center;
}

.auth-nav a {
  padding: 10px 4px;
  color: #52647a;
  text-decoration: none;
}

.auth-nav a[aria-current='page'] {
  border-bottom: 2px solid #426ac0;
  color: #345bae;
  font-weight: 600;
}

.login-card :deep(.el-input__wrapper) {
  min-height: 44px;
  border-radius: 9px;
}

.login-options {
  margin: -3px 0 12px;
}

.login-button {
  width: 100%;
  height: 45px;
  border: 0;
  border-radius: 9px;
  background: linear-gradient(100deg, #3e67be, #625cc2);
  color: #fff;
  font-size: 16px;
  font-weight: 600;
}

.login-button:hover {
  background: linear-gradient(100deg, #355bad, #544eaf);
}

@media (max-width: 720px) {
  .login-container {
    background: radial-gradient(ellipse at top left, #e1edff, transparent 65%), #eeebfc;
  }

  .login-wrapper {
    grid-template-columns: minmax(0, 1fr);
    align-content: center;
    gap: 24px;
    padding: 24px 16px;
  }

  .login-left {
    padding-top: 0;
    text-align: center;
  }

  .features {
    display: none;
  }

  .login-right {
    justify-items: center;
  }
}
</style>
