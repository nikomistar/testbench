// Optional browser check. Run with node --test tests/notes_browser.cjs.
const assert = require('node:assert/strict')
const test = require('node:test')
const path = require('node:path')
const { chromium } = require('playwright')

async function observe(browser, reload) {
  const context = await browser.newContext({ serviceWorkers: 'block' })
  try {
    // Serve exactly two local assets. No server, browser profile or live API required.
    const origin = 'https://notebook.test'
    const files = new Map([
      [origin + '/', ['index.html', 'text/html']],
      [origin + '/notebook.mjs', ['notebook.mjs', 'text/javascript']],
    ])
    await context.route('**/*', route => {
      const asset = files.get(route.request().url())
      if (!asset) return route.abort()
      return route.fulfill({
        path: path.join(__dirname, 'fixtures', 'notes', asset[0]),
        contentType: asset[1],
      })
    })
    const page = await context.newPage()
    page.setDefaultTimeout(5000)
    const button = name => page.getByRole('button', { name, exact: true })
    const notes = name => page.getByRole('list', { name }).getByRole('listitem').allTextContents()
    await page.goto(origin)
    await button('Go offline').click()
    await page.getByLabel('Note', { exact: true }).fill('Draft')
    await button('Add').click()
    if (reload) await page.reload()
    await button('Reconnect').waitFor()
    assert.deepEqual(await notes('On this device'), ['#1 Draft'])
    assert.deepEqual(await notes('On the server'), [])
    await button('Reconnect').click()
    await button('Go offline').waitFor()
    assert.equal(await page.getByRole('status').textContent(), 'Online')
    assert.deepEqual(await notes('On this device'), ['#1 Draft'])
    return await notes('On the server')
  } finally {
    await context.close()
  }
}

test('the teaching app loses sync after reload while the same control syncs', async () => {
  const browser = await chromium.launch({ executablePath: process.env.TESTBENCH_CHROMIUM })
  try {
    assert.deepEqual(await observe(browser, false), ['#1 Draft'])
    assert.deepEqual(await observe(browser, true), [])
  } finally {
    await browser.close()
  }
})
