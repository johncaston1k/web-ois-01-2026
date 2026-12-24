export default defineEventHandler(async event =>
  relayApi(event, '/api/events/' + idParam(event), { method: 'PATCH', body: await readBody(event) }))
