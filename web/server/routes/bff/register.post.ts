export default defineEventHandler(async event => {
  const { full_name, email, password } = await readBody(event)
  const created = await callApi(event, '/api/auth/register', {
    method: 'POST', body: { full_name, email, password },
  })
  if (created.status !== 201) {
    setResponseStatus(event, created.status)
    return created.data
  }
  try {
    const login = await callApi(event, '/api/auth/login', { method: 'POST', body: { email, password } })
    if (login.status >= 200 && login.status < 300) {
      setResponseStatus(event, 201)
      return login.data
    }
  } catch {
    // Созданную учётную запись не нужно создавать повторно.
  }
  setResponseStatus(event, 502)
  return { detail: 'Аккаунт создан. Автоматический вход не удался. Войдите со страницы входа.' }
})
