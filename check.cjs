const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const api = 'http://localhost:8000/api'
const site = 'http://localhost:3000'
async function main() {
  const browser = await chromium.launch({ channel: 'chrome' })
  try {
    for (const [login, status] of [['',404],['anna',404],['chess',404],['admin',200],['it.club',200]]) {
      const ctx = await browser.newContext()
      const page = await ctx.newPage()
      if (login) {
        const data = {email: login+'@web-ois.local', password:'webois-demo'}
        if (login === 'it.club') {
          await page.goto('http://localhost:8000/docs')
          const op = page.locator('.opblock-post').filter({hasText:'/api/auth/login'}).first()
          await op.locator('.opblock-summary').click()
          await op.getByText('Try it out').click()
          await op.locator('textarea').first().fill(JSON.stringify(data))
          const result = page.waitForResponse(r=>r.url().endsWith('/api/auth/login'))
          await op.getByText('Execute',{exact:true}).click()
          assert.equal((await result).status(),201)
        } else {
          assert.equal((await ctx.request.post(api+'/auth/login',{data})).status(),201)
        }
      }
      const code = (await ctx.request.get(api+'/events/4')).status()
      console.log(login||'guest',code)
      assert.equal(code,status)
      assert.equal((await ctx.request.get(api+'/events/1')).status(),200)
      if (!login || login === 'it.club') {
        const r = await page.goto(site+'/events/4')
        console.log('Nuxt',login||'guest',r.status(),await page.locator('h1').first().innerText())
        if (!login) assert.equal(r.status(),404)
      }
      await ctx.close()
    }
    const p = await browser.newPage()
    await p.goto(site+'/?club=1')
    await p.getByText('Ближайшие 7 дней').click()
    await p.waitForURL(u => u.searchParams.get("club")==="1" && u.searchParams.get("days")==="7")
    const html = await (await p.request.get(site+'/?days=7')).text()
    assert.equal((html.match(/class="card"/g)||[]).length,3)
    const club = await p.request.get(site+'/clubs/chess')
    assert.equal(club.status(),200)
    const body = await club.text()
    for (const key of ['og:url','og:title','og:description','og:image','Турнир по шахматам']) assert(body.includes(key),key)
    assert.equal((await p.request.get(site+'/clubs/nope')).status(),404)
    console.log('Фильтры и клубы проверены')
  } finally { await browser.close() }
}
main().catch(e=>{ console.error(e);process.exitCode=1 })
