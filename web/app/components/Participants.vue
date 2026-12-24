<script setup lang="ts">
const props = defineProps<{ id: number }>()
const { data, error } = await useFetch<{full_name: string, created_at: string}[]>(
  '/bff/events/' + props.id + '/participants', { server: false, cache: 'no-store' })
const time = new Intl.DateTimeFormat('ru-RU', { timeZone:'Asia/Tomsk', dateStyle:'short', timeStyle:'short' })
</script>
<template>
  <p v-if="error">Не удалось загрузить список участников</p>
  <section v-else-if="data">
    <h2>Участники ({{ data.length }})</h2>
    <ol><li v-for="(row,i) in data" :key="i">{{ row.full_name }} · {{ time.format(new Date(row.created_at)) }}</li></ol>
  </section>
</template>
