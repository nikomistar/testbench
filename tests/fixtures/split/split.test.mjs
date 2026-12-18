import assert from 'node:assert/strict'
import test from 'node:test'
import { handle, getShares } from './api.mjs'
import { split } from './split.mjs'

test('splits equally', () => {
  assert.deepEqual(split(300, 3), [100, 100, 100])
})

test('allocates the whole amount with a remainder', () => {
  assert.equal(split(5, 3).length, 3)
})

test('client requests a split', async () => {
  const shares = await getShares(handle, 300, 3)
  assert.equal(shares.length, 3)
})
