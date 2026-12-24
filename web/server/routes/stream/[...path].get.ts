// Обрываем upstream при закрытии вкладки, иначе FastAPI продолжает считать зрителя.
export default defineEventHandler(async event => {
  const path = getRouterParam(event, 'path') ?? ''
  if (!/^(seats|events\/\d+\/viewers)$/.test(path)) {
    throw createError({ statusCode: 404 })
  }
  const stop = new AbortController()
  event.node.res.once('close', () => stop.abort())
  const response = await fetch(useRuntimeConfig(event).apiInternalUrl + '/api/live/' + path, {
    signal: stop.signal, headers: { Accept: 'text/event-stream' },
  })
  if (!response.ok || !response.body) throw createError({ statusCode: 502 })
  setResponseHeaders(event, {
    'content-type': 'text/event-stream',
    'cache-control': 'no-cache, no-transform',
    'x-accel-buffering': 'no',
  })
  return sendStream(event, response.body)
})
