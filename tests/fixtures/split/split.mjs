export function split(cents, people) {
  const base = Math.floor(cents / people)
  const extra = cents % people
  return Array.from({ length: people }, (_, i) => base + Number(i < extra))
}
