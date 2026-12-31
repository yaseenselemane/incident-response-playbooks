# Incident Response Playbooks

[![tests](https://github.com/yaseenselemane/incident-response-playbooks/actions/workflows/tests.yml/badge.svg)](https://github.com/yaseenselemane/incident-response-playbooks/actions/workflows/tests.yml)

Short, step-by-step guides for the four incidents a junior SOC analyst sees most. Each one uses the same steps, so nobody has to think about the process at 3 a.m.

| Playbook | Use it when |
|---|---|
| [Phishing email](playbooks/phishing.md) | A user reports a suspicious email |
| [Compromised account](playbooks/compromised-account.md) | Someone else may have signed in |
| [Malware on a computer](playbooks/malware-on-computer.md) | Antivirus raises an alert, or a computer contacts a bad address |
| [Ransomware](playbooks/ransomware.md) | Files cannot be opened, or a ransom note appears |

**Templates:** [incident report](templates/incident-report.md) and [shift handover](templates/shift-handover.md)

## The steps

1. **Confirm** that it is real.
2. **Find** who else is affected.
3. **Contain** it, so it stops spreading.
4. **Recover** to normal.
5. **Close** it with a record and a lesson.

Each playbook ends with clear signs that it is time to **escalate**. The steps follow the common incident response phases described by NIST and SANS.

## How they fit together

The playbooks link to each other. A phishing email where someone entered a password leads to the compromised account playbook. They also link to the tools I wrote for each step, such as [phishing-email-analyzer](https://github.com/yaseenselemane/phishing-email-analyzer) and [ioc-log-scanner](https://github.com/yaseenselemane/ioc-log-scanner).

## Limits

- I wrote these as a student project. They have not been used in a real incident.
- A real team must add its own contact list, tools and approval rules.
- The POPIA note is a reminder, not legal advice.

## Tests

`python -m unittest -v` checks that every playbook has the same steps and that no link between files is broken. GitHub Actions runs it on every push.
