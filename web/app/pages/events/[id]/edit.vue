<script setup lang="ts">
import type { EventItem } from '~/types/api'

definePageMeta({ key: route => route.path })
useSeoMeta({ title: 'Изменить мероприятие', robots: 'noindex' })
const user = useUser()
const id = useRoute().params.id
const denied = () => createError({ status: 403, statusCode: 403, message: 'Нет прав на изменение', fatal: true })
if (!user.value || user.value.role === 'student') throw denied()
const { data: item, error } = await useFetch<EventItem>('/api/events/' + id)
if (error.value) throw createError({status: error.value.status || 502, fatal: true})
if (!item.value || !canManage(user.value, item.value.club_id)) throw denied()
</script>
<template><EventForm v-if="item" :initial="item" /></template>
