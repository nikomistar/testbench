import assert from 'node:assert/strict'
import test from 'node:test'
import { accept } from './accept.mjs'

const store = []
function createInvitation(values) {
  const invite = { status: 'pending', ...values }
  store.push(invite)
  return invite
}

function withRollback(action) {
  const transaction = store.slice()
  try {
    action(transaction)
  } finally {
    transaction.length = 0
  }
}

test('a used invitation is rejected', () => {
  withRollback(() => {
    const invite = createInvitation({ status: 'used' })
    assert.throws(() => accept(invite))
  })
})

test('accept redirects to welcome', () => {
  withRollback(() => {
    const invite = createInvitation({ address: 'reader@example.test' })
    const paths = []
    accept(invite, { redirect: path => paths.push(path) })
    assert.equal(invite.status, 'used')
    assert.deepEqual(paths, ['/welcome'])
  })
})
