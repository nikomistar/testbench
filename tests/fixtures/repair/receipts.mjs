export const v1 = {
  reference: { totalCents: 1200 },
  incident: { totalCents: 1250 },
}

export const v2 = {
  reference: { amounts: { totalCents: 1200 } },
  incident: { amounts: { totalCents: 1250 } },
  detailed: { amounts: { totalCents: 1200, taxCents: 100 }, zone: 'East' },
}
