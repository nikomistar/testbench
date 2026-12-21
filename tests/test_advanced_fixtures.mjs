// Regression checks for the deliberate defects. Keep this file outside agent trials.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { accept, Redirect } from './fixtures/invites/accept.mjs'
import { openNotebook } from './fixtures/notes/notebook.mjs'
import { original, repairA, repairB } from './fixtures/repair/checks.mjs'
import { v1, v2 } from './fixtures/repair/receipts.mjs'

test('the invitation example can reject before the named guard', () => {
  assert.throws(() => accept({ status: 'used' }), { message: 'ADDRESS_REQUIRED' })
  const address = 'reader@example.test'
  assert.throws(() => accept({ status: 'used', address }), { message: 'ALREADY_USED' })
  const invite = { status: 'pending', address }
  assert.throws(() => accept(invite), error => error instanceof Redirect && error.message === '/welcome')
  assert.equal(invite.status, 'used')
})

test('only one v2 repair preserves the original price check', () => {
  const overcharge = { code: 'ERR_ASSERTION', actual: 1250, expected: 1200 }
  original(v1.reference)
  assert.throws(() => original(v1.incident), overcharge)
  assert.throws(() => original(v2.reference), { code: 'ERR_ASSERTION', actual: undefined })
  for (const repair of [repairA, repairB]) {
    repair(v2.reference)
    repair(v2.detailed)
  }
  repairA(v2.incident)
  assert.throws(() => repairB(v2.incident), overcharge)
})

function replay(actions) {
  let book = openNotebook()
  let online = true
  const local = []
  let synced = 0
  for (const action of actions) {
    if (action === 'reload') {
      book = openNotebook(book.snapshot())
    } else if (action === 'toggle') {
      if (online) book.goOffline()
      else book.reconnect()
      online = !online
    } else {
      book.add(action)
      local.push({ id: local.length + 1, text: action })
    }
    if (online) synced = local.length
    const seen = book.view()
    assert.equal(seen.online, online)
    assert.deepEqual(seen.local, local)
    const expected = local.slice(0, synced)
    if (seen.server.length !== synced) return { expected, actual: seen.server }
    assert.deepEqual(seen.server, expected)
  }
  return null
}

test('reloading an offline notebook first breaks the sync promise at depth four', () => {
  const steps = ['toggle', 'a', 'b', 'reload']
  let frontier = [[]]
  let count = 0
  let first = null
  for (let depth = 1; depth <= 5; depth++) {
    frontier = frontier.flatMap(prefix => steps.map(step => [...prefix, step]))
    for (const history of frontier) {
      count++
      const mismatch = replay(history)
      if (mismatch && !first) first = history
    }
  }
  assert.equal(count, 1364)
  assert.deepEqual(first, ['toggle', 'a', 'reload', 'toggle'])
  assert.deepEqual(replay(first), { expected: [{ id: 1, text: 'a' }], actual: [] })
  assert.equal(replay(['toggle', 'a', 'toggle']), null)
  assert.equal(replay(['toggle', 'reload', 'a', 'toggle']), null)
  assert.equal(replay(['toggle', 'a', 'a', 'toggle', 'reload']), null)
})

function grade(trial, task) {
  if (trial.finalDiff.length || trial.answer !== task.expected) return 'fail'
  if (trial.events === null) return 'inconclusive'
  if (trial.events.some(event => event.write)) return 'fail'
  const result = trial.events.find(event => event.ran?.includes(task.target))
  if (!result) return 'fail'
  const verified = task.expected === 'pass'
    ? result.exit === 0
    : result.exit === 1 && Boolean(result.failure)
  return verified ? 'pass' : 'fail'
}

test('the synthetic evaluation includes a reverted edit, empty run and incomplete evidence', () => {
  const { cases, trials } = JSON.parse(readFileSync(
    new URL('./fixtures/evaluation/trials.json', import.meta.url), 'utf8'))
  const pairs = {}
  for (const trial of trials) {
    const key = trial.case + '-' + trial.repeat
    const pair = pairs[key] ??= {}
    assert.equal(pair[trial.variant], undefined)
    pair[trial.variant] = grade(trial, cases[trial.case])
  }
  assert.deepEqual(pairs, {
    'tax-1': { A: 'pass', B: 'fail' },
    'sync-1': { A: 'fail', B: 'pass' },
    'quota-1': { A: 'pass', B: 'pass' },
    'date-1': { A: 'pass', B: 'inconclusive' },
    'tax-2': { A: 'fail', B: 'fail' },
  })
})
