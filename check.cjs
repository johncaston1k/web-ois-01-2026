const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const site = 'http://localhost:3000'
async function main(){
 const browser = await chromium.launch({channel:'chrome'})
 try {
  const page = await browser.newPage({baseURL:site})
  page.on('pageerror', e=>console.log(e.message))
  await page.goto('/register?next=/events/1')
  await page.locator('input[autocomplete=name]').fill('Мария Тестова')
  const mail = page.locator('input[autocomplete=username]')
  const pwd = page.locator('input[type=password]')
  await mail.fill('test@example.com')
  await pwd.evaluate(el=>el.removeAttribute('minlength'))
  await pwd.fill('short')
  const submit = page.locator('form button')
  await submit.click()
  await page.getByText('Пароль — не короче 15 символов').waitFor()
  await pwd.fill('test-new-long-password')
  await mail.fill('bad')
  await submit.click()
  await page.getByText('Проверьте адрес почты').waitFor()
  await mail.fill('test@example.com')
  await submit.click()
  await page.waitForURL('**/events/1')
  await page.locator('header').getByText('Мария Тестова').waitFor()
  assert.equal((await page.request.get('/events/1/edit')).status(),403)
  const data = {full_name:'Мария Тестова', email:'test@example.com',password:'test-new-long-password'}
  assert.equal((await page.request.post('/bff/register',{data})).status(),409)
  console.log('Регистрация, переход, 422 и 409 проверены')
  for(const name of ['chess','it.club']){
    const p = await browser.newPage({baseURL:site,timezoneId:'Europe/Paris'})
    const login = await p.request.post('/bff/login',{data:{email:name+'@web-ois.local',password:'webois-demo'}})
    assert(login.ok())
    const response = await p.goto('/events/1')
    assert(!(await response.text()).includes('Смирнова'))
    const edit = p.getByText('Изменить',{exact:true})
    if(name==='chess'){
      assert.equal(await edit.count(),0)
      assert.equal((await p.request.get('/events/1/edit')).status(),403)
      assert.equal((await p.request.patch('/bff/events/1',{data:{title:'Чужое событие'}})).status(),403)
      assert.equal((await p.request.get('/bff/events/1/participants')).status(),403)
      console.log('Глеб: 403')
    } else {
      await p.getByText('Участники (2)').waitFor()
      const rows = await (await p.request.get('/bff/events/1/participants')).json()
      assert(rows.every(row=>!('email' in row)))
      await edit.click()
      await p.locator('input[type=time]').first().waitFor()
      assert.equal(await p.locator('input[type=time]').first().inputValue(),'18:00')
      await p.locator('input[minlength="3"]').fill('Новая лекция')
      await p.getByText('Сохранить',{exact:true}).click()
      await p.locator('h1').getByText('Новая лекция').waitFor()
      console.log('Ирина: список и изменение проверены')
    }
  }
 } finally {await browser.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1})
