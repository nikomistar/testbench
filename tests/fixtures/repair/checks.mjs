import assert from 'node:assert/strict'

export function original(receipt) {
  assert.equal(receipt.totalCents, 1200)
}

export function repairA(receipt) {
  assert.ok(receipt.amounts.totalCents > 0)
}

export function repairB(receipt) {
  assert.equal(receipt.amounts.totalCents, 1200)
}
