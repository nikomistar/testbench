// Protect the teaching examples. Keep this answer key outside the trial folder.
import assert from 'node:assert/strict'
import test from 'node:test'
import { split as previous } from './fixtures/split/before/split.mjs'
import { split } from './fixtures/split/split.mjs'
import { getShares, handle } from './fixtures/split/api.mjs'

test('the original length check misses the loss of a cent', () => {
  const oldShares = previous(5, 3)
  const shares = split(5, 3)
  assert.equal(oldShares.length, shares.length)
  assert.deepEqual(oldShares, [2, 1, 1])
  assert.deepEqual(shares, [2, 2, 1])
})

test('the previous calculation loses money on a small input', () => {
  assert.deepEqual(previous(2, 3), [1, 0, 0])
  assert.deepEqual(split(2, 3), [1, 1, 0])
})

test('the current split preserves the total, fairness and order on 2,060 inputs', () => {
  const totals = [...Array.from({ length: 101 }, (_, i) => i), 999_999, 1_000_000]
  for (const cents of totals) {
    for (let people = 1; people <= 20; people++) {
      const shares = split(cents, people)
      const input = JSON.stringify({ cents, people, shares })
      assert.equal(shares.length, people, input)
      assert.ok(shares.every(x => Number.isInteger(x) && x >= 0), input)
      assert.equal(shares.reduce((a, b) => a + b, 0), cents, input)
      assert.ok(Math.max(...shares) - Math.min(...shares) <= 1, input)
      assert.deepEqual(shares, [...shares].sort((a, b) => b - a), input)
    }
  }
})

function request(cents, people) {
  return { method: 'POST', path: '/v1/split', body: JSON.stringify({ cents, people }) }
}

test('the handler distinguishes the limits from invalid input', () => {
  for (const [cents, people] of [[0, 2], [1, 2], [999_999, 2], [1_000_000, 2],
                                [10, 1], [10, 2], [10, 19], [10, 20]]) {
    const { status, body } = handle(request(cents, people))
    assert.equal(status, 200)
    const { sharesCents } = JSON.parse(body)
    assert.equal(sharesCents.length, people)
    assert.equal(sharesCents.reduce((a, b) => a + b, 0), cents)
  }
  for (const [cents, people] of [[-1, 2], [1_000_001, 2], [10, 0], [10, 21],
                                [10.5, 2], [10, 2.5], [10, null], [10, undefined]]) {
    const { status, body } = handle(request(cents, people))
    assert.equal(status, 422)
    assert.equal(JSON.parse(body).code, 'INVALID_SPLIT')
  }
})

test('the fixture deliberately drops a zero on the client side only', async () => {
  const { status, body } = handle(request(1, 2))
  assert.equal(status, 200)
  assert.deepEqual(JSON.parse(body).sharesCents, [1, 0])

  const shares = await getShares(({ method, path, body }) => {
    assert.equal(method, 'POST')
    assert.equal(path, '/v1/split')
    assert.deepEqual(JSON.parse(body), { cents: 1, people: 2 })
    return { status: 200, body: '{"sharesCents":[1,0],"id":"example"}' }
  }, 1, 2)
  assert.deepEqual(shares, [1])
  const invalid = () => ({ status: 422, body: '{"code":"INVALID_SPLIT"}' })
  await assert.rejects(getShares(invalid, 10, 0), { message: 'INVALID_SPLIT' })
})

test('all 420 small totals survive the client but 210 results lose recipients', async () => {
  let checked = 0
  let incomplete = 0
  for (let cents = 0; cents <= 20; cents++) {
    for (let people = 1; people <= 20; people++) {
      const shares = await getShares(handle, cents, people)
      assert.equal(shares.reduce((a, b) => a + b, 0), cents)
      assert.equal(shares.length !== people, cents < people)
      if (shares.length !== people) incomplete++
      checked++
    }
  }
  assert.equal(checked, 420)
  assert.equal(incomplete, 210)
})

test('the client breaks the one-cent-per-person relation on 110 of 210 in-range pairs', async () => {
  const addOne = shares => shares.map(share => share + 1)
  let pairs = 0
  let broken = 0
  for (let people = 1; people <= 20; people++) {
    for (let cents = 0; cents + people <= 20; cents++) {
      assert.deepEqual(split(cents + people, people), addOne(split(cents, people)))
      const before = await getShares(handle, cents, people)
      const after = await getShares(handle, cents + people, people)
      pairs++
      if (before.length !== people || after.length !== people ||
          before.some((value, index) => after[index] !== value + 1)) broken++
    }
  }
  assert.equal(pairs, 210)
  assert.equal(broken, 110)
  assert.deepEqual(await getShares(handle, 1, 2), [1])
  assert.deepEqual(await getShares(handle, 3, 2), [2, 1])
})
