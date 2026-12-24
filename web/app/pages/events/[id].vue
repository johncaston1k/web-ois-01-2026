<script setup lang="ts">
import type { EventItem } from '~/types/api'

const route = useRoute()
const config = useRuntimeConfig()

const { data: event, error, refresh } = await useFetch<EventItem>(() => `/api/events/${route.params.id}`)

if (error.value) {
  const notFound = error.value.status === 404 || error.value.status === 422
  throw createError({
    status: notFound ? 404 : 502,
    statusText: notFound ? 'Not Found' : 'Bad Gateway',
    message: notFound ? 'Такого мероприятия нет' : 'Не удалось загрузить мероприятие',
    fatal: true,
  })
}

const active = useStreamsActive()
const statuses = useSeatStatus()
const ready = useSnapshotReady()
const open = computed(() => {
  const item = event.value
  if (!item) return false
  if (statuses.value[item.id]) return statuses.value[item.id] === 'published'
  return !ready.value && item.status === 'published'
})
const count = ref<number | null>(null)
if (import.meta.client) {
  watch([() => event.value?.id, active], ([id, enabled], _, cleanup) => {
    count.value = null
    if (!enabled || !id) return
    const stream = new EventSource('/api/live/events/' + id + '/viewers')
    stream.addEventListener('viewers', msg => { count.value = JSON.parse(msg.data).count })
    cleanup(() => stream.close())
  }, { immediate: true })
}
const STATUS: Record<string, string> = {
  pending: 'На модерации',
  rejected: 'Отклонено',
  cancelled: 'Отменено',
}

const when = computed(() =>
    event.value ? `${formatDate(event.value.starts_at)}, ${formatTimeRange(event.value.starts_at, event.value.ends_at)}` : '',
)

const description = computed(() =>
    event.value ? `${when.value}, ${event.value.room.name}. ${event.value.description}` : '',
)

useSeoMeta({
  title: () => event.value?.title,
  description,
  ogTitle: () => event.value?.title,
  ogDescription: description,
  ogImage: `${config.public.siteUrl}/og-default.png`,
  ogImageWidth: 1200,
  ogImageHeight: 630,
  ogUrl: () => `${config.public.siteUrl}/events/${route.params.id}`,
  ogType: 'website',
  ogSiteName: 'WEB-ОИС',
  ogLocale: 'ru_RU',
  twitterCard: 'summary_large_image',
})
</script>

<template>
  <article v-if="event" class="event">
    <NuxtLink to="/" class="back">← Вся афиша</NuxtLink>
    <p class="card__club">{{ event.club?.name }}</p>
    <h1>{{ event.title }}</h1>
    <p>Сейчас смотрят: {{ count ?? '…' }}</p>

    <dl class="facts">
      <dt>Когда</dt>
      <dd>{{ when }}</dd>
      <dt>Где</dt>
      <dd>{{ event.room?.name }}, {{ event.room?.building }}</dd>
      <dt>Места</dt>
      <dd><SeatsLabel v-if="open" :event="event" show-capacity /><span v-else>Мест нет</span></dd>
    </dl>

    <p class="event__description">{{ event.description }}</p>

    <RegisterButton v-if="open" :event="event" @changed="refresh()" />
  </article>
</template>
