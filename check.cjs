const {chromium} = require('playwright')
const {execFileSync} = require('node:child_process')
const assert = require('node:assert/strict')
const wait = ms=>new Promise(resolve=>setTimeout(resolve,ms))
const sql = query=>execFileSync('docker',['compose','exec','-T','db','psql','-U','webois','-v','ON_ERROR_STOP=1','-c',query])
const api = 'http://localhost:8000/api'
async function main(){
 const browser = await chromium.launch({channel:'chrome'})
 try {
  const ctx = await browser.newContext({baseURL:'http://localhost:3000'})
  const p = await ctx.newPage()
  p.on('pageerror', e=>console.log(e.message))
  p.on('response', r=>{if(r.url().includes('/live/'))console.log('Stream',r.url(),r.status())})
  await p.goto('/events/1')
  await p.getByText('● на связи').waitFor()
  await p.getByText('Сейчас смотрят: 1').waitFor()
  const second = await ctx.newPage()
  await second.goto('/events/1')
  await p.getByText('Сейчас смотрят: 2').waitFor()
  await second.close()
  await p.getByText('Сейчас смотрят: 1').waitFor()
  console.log('Зрители 1 2 1')
  const org = await browser.newContext()
  assert((await org.request.post(api+'/auth/login',{data:{email:'it.club@web-ois.local',password:'webois-demo'}})).ok())
  const result = await org.request.patch(api+'/events/1',{data:{capacity:35}})
  assert.equal(result.status(),200)
  await p.getByText(/осталось 33 места/).waitFor()
  console.log('PATCH 35, мест 33')
  sql("BEGIN; UPDATE events SET capacity=30 WHERE id=1; ROLLBACK")
  await wait(600)
  await p.getByText(/осталось 33 места/).waitFor()
  sql("UPDATE events SET status='cancelled' WHERE id=1")
  await p.getByText('Мест нет').waitFor()
  assert.equal(await p.locator('.register').count(),0)
  sql("UPDATE events SET status='published' WHERE id=1")
  await p.locator('.register').waitFor()
  console.log('Отмена и публикация прошли')
  const cdp = await ctx.newCDPSession(p)
  await cdp.send('Network.enable')
  const streams = []
  cdp.on('Network.requestWillBeSent', e=>{if(e.type==='EventSource') streams.push(e.request.url)})
  await p.evaluate(()=>{
    Object.defineProperty(document,'visibilityState',{configurable:true,value:'hidden'})
    document.dispatchEvent(new Event('visibilitychange'))
  })
  await p.getByText('○ переподключаемся…').waitFor({timeout:75000})
  const student = await browser.newContext()
  await student.request.post(api+'/auth/login',{data:{email:'vera@web-ois.local',password:'webois-demo'}})
  assert.equal((await student.request.post(api+'/events/1/registrations')).status(),201)
  await p.evaluate(()=>{
    delete document.visibilityState
    document.dispatchEvent(new Event('visibilitychange'))
  })
  await p.getByText(/осталось 32 места/).waitFor()
  console.log('После минуты',streams)
  assert(streams.some(url=>url.endsWith('/seats')))
  await ctx.close()
  const tabs = await browser.newContext({baseURL:'http://localhost:3000'})
  const pages = []
  for(let i=1;i<=7;i++){
    const page = await tabs.newPage()
    pages.push(page)
    try{
      await page.goto('/',{timeout:5000,waitUntil:'domcontentloaded'})
      await page.getByText('● на связи').waitFor({timeout:4000})
      console.log('Вкладка',i,'открыта',await page.evaluate(()=>performance.getEntriesByType('navigation')[0].nextHopProtocol))
    }catch{ console.log('Вкладка',i,'ожидает') }
  }
  await pages[0].close()
  await wait(3000)
  console.log('Седьмая после закрытия первой',await pages[6].getByText('● на связи').isVisible())
 } finally {await browser.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1})
