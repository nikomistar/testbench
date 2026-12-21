// Selected by the browser runner when that runner is available.
export async function checkLanding(page) {
  await page.goto('/welcome')
  await page.getByRole('heading', { name: 'Welcome' }).waitFor()
}
