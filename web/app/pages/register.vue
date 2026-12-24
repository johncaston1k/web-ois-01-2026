<script setup lang="ts">
import type { User } from '~/types/api'

const route = useRoute()
const user = useUser()

const name = ref('')
const errors = ref<Record<string, string>>({})
const email = ref('')
const password = ref('')
const error = ref('')
const pending = ref(false)

const next = computed(() => {
  const value = String(route.query.next ?? '/')
  return value.startsWith('/') && !value.startsWith('//') && !value.startsWith('/\\') ? value : '/'
})

async function submit() {
  error.value = ''
  errors.value = {}
  pending.value = true
  try {
    user.value = await $fetch<User>('/bff/register', {
      method: 'POST',
      body: { full_name: name.value, email: email.value, password: password.value },
    })
    await navigateTo(next.value)
  }
  catch (e) {
    const response = e as { statusCode?: number, response?: { status: number }, data?: { detail?: unknown } }
    const status = response.response?.status ?? response.statusCode
    if (status === 409) errors.value.email = 'Этот email уже зарегистрирован'
    else if (status === 422 && Array.isArray(response.data?.detail)) {
      for (const item of response.data.detail) {
        const field = item.loc.at(-1)
        errors.value[field] = field === 'password'
          ? (password.value.length > 128 ? 'Пароль слишком длинный' : 'Пароль — не короче 15 символов')
          : field === 'email' ? 'Проверьте адрес почты' : 'Укажите имя от 2 до 200 символов'
      }
    } else error.value = apiErrorMessage(e)
  }
  finally {
    pending.value = false
  }
}

useSeoMeta({ title: 'Регистрация', robots: 'noindex' })
</script>

<template>
  <form class="form" @submit.prevent="submit">
    <h1>Регистрация</h1>
    <label class="field">
      <span>Имя</span>
      <input v-model.trim="name" autocomplete="name" required minlength="2" maxlength="200">
      <small v-if="errors.full_name" class="form__error">{{ errors.full_name }}</small>
    </label>
    <label class="field">
      <span>Email</span>
      <input v-model="email" inputmode="email" autocomplete="username" required>
      <small v-if="errors.email" class="form__error">{{ errors.email }}</small>
    </label>
    <label class="field">
      <span>Пароль</span>
      <input v-model="password" type="password" autocomplete="new-password" minlength="15" maxlength="128" required>
      <small v-if="errors.password" class="form__error">{{ errors.password }}</small>
    </label>
    <p v-if="error" class="form__error" role="alert">{{ error }}</p>
    <button class="button" :disabled="pending">{{ pending ? 'Создаём…' : 'Зарегистрироваться' }}</button>
    <NuxtLink :to="{path:'/login', query:{next}}">Войти</NuxtLink>
  </form>
</template>