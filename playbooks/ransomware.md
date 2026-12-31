# Playbook: Ransomware

**Use this when** files cannot be opened, have a strange new extension, or a ransom note appears.
**Severity:** Critical, always. Call the incident lead at once, day or night.

## 1. Confirm

- Take a photo of the ransom note and one affected file name.
- Note the time and the first computer that reported it.
- Do not reply to the attacker.

## 2. Find who else is affected

- Check file servers for many files changing in a short time.
- Find the account and the computer making the changes.
- Check whether large uploads left the network in the days before. Many groups copy data first.

## 3. Contain

Speed matters more than a perfect picture:

1. Disconnect affected computers from the network. Leave them switched on.
2. Disconnect the backup system, so it cannot be encrypted too.
3. Disable the accounts the attacker used.
4. If it is still spreading, disconnect whole network segments.

## 4. Recover

- Find and close the way in **before** restoring, or it will happen again.
- Check that the backups are clean and complete.
- Rebuild in this order: sign-in servers, core services, business systems, user computers.
- Reset every password, starting with administrators.

## 5. Close

- Write the timeline from first access to recovery.
- Compare the real recovery time with the target.
- Background reading: [transnet-ransomware-research](https://github.com/yaseenselemane/transnet-ransomware-research).

## Escalate if

Always escalate. Management decides about legal advice, insurance, the police, the regulator, and any contact with the attacker. An analyst never makes the payment decision.
