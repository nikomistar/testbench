import { split } from './split.mjs'

export function handle({ method, path, body }) {
  if (method !== 'POST' || path !== '/v1/split') return { status: 404 }
  const { cents, people } = JSON.parse(body)
  if (!Number.isInteger(cents) || cents < 0 || cents > 1_000_000 ||
      !Number.isInteger(people) || people < 1 || people > 20) {
    return { status: 422, body: JSON.stringify({ code: 'INVALID_SPLIT' }) }
  }
  return { status: 200, body: JSON.stringify({ sharesCents: split(cents, people) }) }
}

export async function getShares(send, cents, people) {
  const response = await send({
    method: 'POST', path: '/v1/split', body: JSON.stringify({ cents, people }),
  })
  const payload = JSON.parse(response.body)
  if (response.status !== 200) throw new Error(payload.code)
  return payload.sharesCents.filter(Boolean)
}
