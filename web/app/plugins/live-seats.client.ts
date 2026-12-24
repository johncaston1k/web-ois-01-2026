import type { SeatsUpdate } from '~/types/api'

export default defineNuxtPlugin(() => {
  const live = useLiveSeats()
  const statuses = useSeatStatus()
  const limits = useLimits()
  const ready = useSnapshotReady()
  const active = useStreamsActive()
  const connected = useConnected()
  let source: EventSource | undefined
  let timer: ReturnType<typeof setTimeout> | undefined

  function apply(item: SeatsUpdate) {
    live.value[item.event_id] = item.free_seats
    statuses.value[item.event_id] = item.status
    if (item.capacity != null) limits.value[item.event_id] = item.capacity
  }

  function start() {
    active.value = true
    if (source && source.readyState !== EventSource.CLOSED) return
    const stream = new EventSource('/api/live/seats')
    source = stream
    function update() {
      if (source === stream) connected.value = stream.readyState === EventSource.OPEN
    }
    stream.onopen = update
    stream.onerror = update
    stream.addEventListener('snapshot', message => {
      const items: SeatsUpdate[] = JSON.parse(message.data)
      statuses.value = {}
      limits.value = {}
      live.value = {}
      items.forEach(apply)
      ready.value = true
    })
    stream.addEventListener('seats', message => apply(JSON.parse(message.data)))
  }

  function stop() {
    active.value = false
    source?.close()
    source = undefined
    connected.value = false
  }

  function visibility() {
    clearTimeout(timer)
    if (document.visibilityState === 'hidden') timer = setTimeout(stop, 60000)
    else start()
  }

  onNuxtReady(() => {
    start()
    visibility()
    document.addEventListener('visibilitychange', visibility)
    window.addEventListener('pagehide', stop)
    window.addEventListener('pageshow', visibility)
  })
})
