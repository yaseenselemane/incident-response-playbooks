# Playbook: Phishing email

**Use this when** a user reports a suspicious email, or a mail filter raises an alert.
**Usual severity:** Low if nobody clicked. High if someone entered a password or opened a file.

## 1. Confirm

- Get the original email as an attachment, not a forwarded copy. Forwarding removes the headers.
- Check the SPF, DKIM and DMARC results, the real sender address, and where the links go. [phishing-email-analyzer](https://github.com/yaseenselemane/phishing-email-analyzer) does this without opening anything.
- Ask the user, without blame: did you click, enter a password, or open a file? When?

**Not phishing?** Thank the user, record it and close.

## 2. Find who else is affected

- Search all mailboxes for the same sender, subject, link or attachment.
- Search proxy and DNS logs for anyone who visited the link.
- For each person who clicked, check sign-ins since that time for new countries or devices.

## 3. Contain

- Remove the email from every mailbox.
- Block the sender, the domain and the link.
- **Password entered?** Follow [Compromised account](compromised-account.md).
- **File opened?** Follow [Malware on a computer](malware-on-computer.md).

## 4. Recover

- Unblock anything that was blocked by mistake.
- Tell the affected users what happened and what to do next.

## 5. Close

- Record how many people received it, clicked it and reported it.
- Add the indicators to the block list.
- Decide: would a mail rule have stopped this?

## Escalate if

- A manager, finance or admin account was involved.
- More than five people entered a password.
- Money was sent. Contact the bank immediately.
