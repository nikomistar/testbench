export function openNotebook(snapshot) {
  const state = snapshot ? JSON.parse(snapshot) : { online: true, local: [], server: [] }
  const pending = []
  return {
    add(text) {
      const note = { id: state.local.length + 1, text }
      state.local.push(note)
      if (state.online) state.server.push(note)
      else pending.push(note)
    },
    goOffline() {
      state.online = false
    },
    reconnect() {
      state.online = true
      state.server.push(...pending.splice(0))
    },
    snapshot: () => JSON.stringify(state),
    view: () => structuredClone(state),
  }
}
