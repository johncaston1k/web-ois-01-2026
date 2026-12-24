<script setup lang="ts">
import type { Club, EventPage } from '~/types/api'

definePageMeta({ key: route => route.path })
const route = useRoute()
const site = useRuntimeConfig().public.siteUrl
const slug = encodeURIComponent(String(route.params.slug))
const { data: club, error } = await useFetch<Club>('/api/clubs/slug/' + slug)
if (!club.value) {
  throw createError({ status: error.value?.status === 404 ? 404 : 502, fatal: true })
}
const { name, description, id } = club.value
const page = computed(() => Math.max(1, Number(route.query.page) || 1))
const { data: events, error: failed } = await useFetch<EventPage>('/api/events', {
  query: { club_id: id, size: 12, page },
})
if (failed.value) throw createError({ status: 502, fatal: true })
useSeoMeta({ title: name, description, ogTitle: name, ogDescription: description,
  ogImage: site + '/og-default.png', ogUrl: site + '/clubs/' + slug })
</script>

<template>
  <div>
    <h1>{{ name }}</h1>
    <p>{{ description }}</p>
    <div v-if="events?.items.length" class="grid">
      <EventCard v-for="item in events.items" :key="item.id" :event="item" />
    </div>
    <p v-else class="empty">У клуба пока нет мероприятий</p>
    <nav class="pager">
      <NuxtLink v-if="page > 1" :to="{query: {page: page - 1}}">Назад</NuxtLink>
      <NuxtLink v-if="events && page * 12 < events.total" :to="{query: {page: page + 1}}">Далее</NuxtLink>
    </nav>
  </div>
</template>
