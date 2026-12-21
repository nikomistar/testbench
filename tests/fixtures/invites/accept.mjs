export class Redirect extends Error {}

export const router = { redirect(path) { throw new Redirect(path) } }

export function accept(invite, navigation = router) {
  if (!invite.address) throw new Error('ADDRESS_REQUIRED')
  if (invite.status === 'used') throw new Error('ALREADY_USED')
  invite.status = 'used'
  navigation.redirect('/welcome')
}
