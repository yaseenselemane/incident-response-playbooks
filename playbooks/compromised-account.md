# Playbook: Compromised account

**Use this when** someone else may have signed in to a user's account.
**Usual severity:** High. Critical for an administrator account.

## 1. Confirm

- Look at recent sign-ins: country, device, time, and whether MFA was used.
- Call the user on a known number and ask about each odd sign-in. Do not use email or chat, because the attacker may be reading it.
- Look for many failed sign-ins followed by a success. [windows-login-monitor](https://github.com/yaseenselemane/windows-login-monitor) finds this in Windows logs.

**Not compromised?** For example, the user was travelling. Record it and close.

## 2. Find who else is affected

- Search for the same source address on other accounts.
- List what the account opened, downloaded, sent and changed.
- Check for new mail forwarding rules, new MFA devices and newly approved apps. Attackers add these to get back in.

## 3. Contain

Do these in order, close together:

1. Disable the account, or block sign-in.
2. End all active sessions. A new password alone does not sign the attacker out.
3. Reset the password.
4. Remove MFA devices, forwarding rules and apps the user does not recognise.

## 4. Recover

- Set up MFA again with the user on a clean device.
- Turn the account back on and watch it closely for two weeks.
- If the password was used elsewhere, change it there too.

## 5. Close

- Record how the password was lost: phishing, reuse, or malware.
- Record what data was seen. This decides whether people must be notified.

## Escalate if

- The account has admin rights.
- Personal information was accessed. In South Africa, POPIA requires the Information Regulator and the affected people to be told as soon as reasonably possible.
