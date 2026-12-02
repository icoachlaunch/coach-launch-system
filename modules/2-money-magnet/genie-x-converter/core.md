<!-- ═══════════════════════════════════════════════════════════════════════════
  GENIE X CONVERTER™ EMAILS - CORE  (one source for both editions)
  Edit the sequence map, the rules, the email anatomy, the merge-tag map and the naming HERE,
  never in the built files.
  Built into:  member edition   modules/2-money-magnet/genie-x-converter/genie-x-converter-prompt.md (member-shell.md + this)
               agency edition   CLIENT ENGINE/skills/cl-geniex-event-emails/SKILL.md (operator-shell.md + this)
  Build:  powershell -ExecutionPolicy Bypass -File scripts\build_from_core.ps1 -Module genie-x-converter
  "The person you're building with" = the coach (member edition) or the Coach Launch operator (agency edition).
═══════════════════════════════════════════════════════════════════════════ -->

# THE CORE · Genie X Converter™ emails

Everything below is shared by the member and agency editions. The steps above say when to use each part.

## Core A · The sequences

The Genie X Converter™ is the email (and SMS) side of the event: it gets the right people registered,
gets them in the room live, and turns the room into the one next step. Each sequence goes to one group
of people and has one job.

| # | Sequence | Goes to | Emails | Send | Its one job |
|---|---|---|---|---|---|
| 1 | **Invitation** | The list, before they register | 9 | One a day, 9 days before to 1 day before | Get them registered |
| 2 | **Registration · VIP NO** (or the free/standard ticket) | Registered, said no to VIP | Confirmation + 7 + 3 | Confirmation the moment they register · one a day 7 to 1 days before · morning of · 1 hour before · at the start time | Get them in the room live |
| 3 | **Registration · VIP YES** | Registered and bought VIP | Confirmation + 7 + 3 | Same timing as 2 | Get them in the room live, using every VIP perk |
| 4 | **VIP party** (only if the VIP has a live session) | VIP buyers (and their +1) | Welcome + 4 | The moment they upgrade · 3 hours after the event · morning of the session · 1 hour before · at the start time | Get them to the VIP session with their work ready |
| 5 | **Close-out** | Came live | 7 | Day 1 8am + 7pm · Day 2 8am + 7pm · Day 3 8am + 2pm + about 3 hours before the deadline | The one call to action from the event |
| 6 | **Replay** (or **Missed it**, if no replay was promised) | Registered, didn't come | 7 | Same timing as 5 | Watch it properly, then the same call to action |
| 7 | **SMS** | Registered (reminders) · came live (close-out) | 4 + 4 | 1 day before · morning of · 1 hour before · at the start time; close-out on the deadline days | Get them to the link at the right moment |

**Smaller events.** A short workshop or a first event can drop to: Invitation 5, Registration confirmation +
3 + 3, Close-out 4, Replay 4. Keep the timing pattern (last pre-event email the day before; the day-of three
always stay).

**Close-out window.** The default is 72 hours from the end of the event, with the deadline at the end of
Day 3. If the person's documents set a different window or deadline (e.g. 74 hours), use theirs everywhere:
every email, every SMS and every heading.

**Paid ticket.** If the event sells a ticket, the Invitation sequence sells the ticket, and "registered"
means "bought a ticket" in every sequence after it. The VIP is the upgrade on top.

## Core B · The rules (every sequence, every email)

1. **One job, one call to action.** Every email ends with one button or one link. Never two offers, never
   "or if you prefer".
2. **Never a "reply" call to action.** No "reply to this email", "reply YES", "write to me" or "text back",
   not even in a P.S. The only SMS reply is the opt-out.
3. **Sell only the call to action.** After the event, the emails offer the one next step from the Money Model
   (a strategy session, an application, the program). Never a credit toward another offer, a membership or
   a second investment.
4. **Each email only knows what its reader knows.**
   - Invitation: they haven't registered, so they've never seen the VIP. No VIP, no upgrade, no VIP perks,
     no "the replay is for VIPs". Never ask them to bring the Event Magnet™: they don't have it yet.
   - VIP NO: they saw the VIP and said no, so the VIP may be offered again, once per email, in the P.S.
   - VIP YES: they bought it, so speak to their perks and how to use them.
   - Close-out and Replay: split who came from who didn't, and only promise a recording the event allows.
   - **The Event Magnet™ appears only once they have it.** Check how and when it's delivered (in the
     confirmation email? live in the room?). If it's emailed on registration, the confirmation carries the
     link and the reminders ask them to print it and have it ready. If it's handed out live, no pre-event
     email asks them to download or print it.
5. **Never invent.** No stats, results, testimonials, stories, deadlines, spots or bonuses that aren't in the
   person's documents. A real limit (5 sessions, applications close at the deadline) may be used; a fake one
   never.
6. **Dates, times and links are never typed in.** Every date, time, timezone, link, passcode and deadline is
   a `[CAPS]` placeholder (Core D). Never ask for them.
7. **Use the real names.** The event's name, the Event Magnet™ name, the offer and the bonuses exactly as
   the documents write them. The tool's name comes from the finished artwork or the approved spec, never a
   working name from a draft.
8. **Their voice wins.** The house style (story-led, direct, warm urgency, ✅ walk-aways, emoji in buttons) is
   the default. Wherever the person's Brand Voice says otherwise (banned words, no exclamation marks, no
   emoji, "investment" not "price", their spellings), the Brand Voice wins. Urgency is then the plain fact
   of the deadline, never pressure.
9. **One sentence or two per paragraph.** Short words. The first line earns the second.

## Core C · The anatomy of an email

Every email is written in this shape, so it can be read, approved and loaded the same way:

```
## [Sequence] · Email [#] · [timing]
**Send:** [when, in words: e.g. 7 days before · Day 2 8am]
**Story / angle:** [the one idea this email carries]
**Subject:** [first name merge tag, then a short hook]
**Alt subject:** [a second angle]
**Preview:** [one line that adds to the subject, never repeats it]

Hi {{first_name}},

[Body: one story or one belief, told in their voice, that leads to this email's one job]

⏳ [COUNTDOWN TIMER: set to the event start time]    (pre-event)  or  [CLOSE-OUT TIMER: set to the deadline]

**[Event name]**                                  (pre-event emails: the details block)
- 📅 [DAY, DATE]
- ⏰ [TIME + TIMEZONE] · [length]
- 📍 Live on [platform] · [ZOOM LINK]
- ✏️ [what to bring, from the event's own instructions]

👉 [BUTTON TEXT IN CAPS]

[Sign-off line],
[Host name]

**P.S.** [one line: VIP NO = the VIP pitch tied to today's story · close-out = the deadline · otherwise the CTA again]
```

- **Confirmation emails are the most important ones.** They confirm the seat in the first line, give the
  details block and the add-to-calendar button, deliver the Event Magnet™ if it's emailed on registration,
  and (VIP NO) make one honest VIP pitch with the stack, each item's value, the total and the VIP investment
  from the Money Model.
- **Day-of emails are short:** morning of (what to have ready), 1 hour before (the link and the first thing
  they'll do), we're live (the button, nothing else).
- **Close-out emails** each take one belief that stops people acting ("I need to learn more first", "is this
  a sales call?", "my business is different"), close the gap with a true story from the documents, list what
  they get from the call to action, and end on the button and the real deadline.
- **SMS:** plain text only (no emoji, no ™, no curly quotes), one link, under 160 characters where possible,
  and every text ends "Reply STOP to opt out."

## Core D · Placeholders and merge tags

The emails are written with `[CAPS]` placeholders. Each one maps to a HighLevel (GHL) custom value. Other
CRMs use their own field names: keep the placeholder and swap in the field.

| Placeholder in the copy | GHL merge tag or custom value |
|---|---|
| {{first_name}} | {{contact.first_name}} |
| Event name | {{custom_values.ee_event_name}} |
| [DAY, DATE] · [TIME + TIMEZONE] | {{custom_values.ee_time_and_date}} |
| [TIME + TIMEZONE] on its own | {{custom_values.ee_event_time}} |
| Event date on its own | {{custom_values.ee_event_date}} |
| VIP start time and date | {{custom_values.ee_vip_time_and_date}} / ee_vip_start_time_only |
| [PASSCODE] | {{custom_values.ee_zoom_pw}} |
| [MEETING ID] | {{custom_values.ee_zoom_meeting_id}} |
| [VIP DEADLINE] | {{custom_values.ee_vip_deadline}} |
| [COUNTDOWN TIMER] | {{custom_values.ee_countdown_timer_code}} |
| Sign-off and host block | ee_email_signoff_1, ee_host_name_for_emails, ee_host_title, ee_business_name |
| Host photo | ee_email_host_profile_pic |
| Footer | ee_email_footer_co_details, ee_email_footer_copyright_text |

**Links.** Keep the link wording, remove the brackets and set the custom value as the URL. Never put a URL
custom value in as plain text.

| Link text | URL |
|---|---|
| ZOOM LINK | {{custom_values.ee_zoom_gate_page}} |
| UPGRADE LINK | {{custom_values.ee_vip_upgrade_page}} |
| ADD TO CALENDAR LINK | ee_add_to_calendar_link_ga (non-VIP sequences) or ee_add_to_calendar_link_vip (VIP sequences) |
| Offer doc link | {{custom_values.ee_offer_doc_link}} |

**The offer doc link is client-specific.** There is no global "CODEX LINK". Name the link after the person's
own offer doc or Event Magnet™, e.g. "[CODEX LINK]" when the doc is The Income Leap Codex™. Another might be
"WORKBOOK LINK" or "BLUEPRINT LINK".

**Buttons** (e.g. "YES, I WANT THE VIP EXPERIENCE", "JOIN THE MASTERCLASS NOW") get the matching custom value
as their URL.

## Core E · Naming, in send order

**Folder (one per sequence):** a short label for the group and the stage, e.g. `VIP_no_Pre-event`,
`VIP_yes_Pre-event`, `Close-out`, `Replay`.

**Emails:** number first, in send order, then the prefix, "Email" and the timing:

`[#]. [Prefix]_Email_[Timing]`

Timing labels:
- Instant sends: Instant Confirmation (or the sequence's own label for the instant email)
- Days before: 7D Before, 6D Before ... 1D Before
- Event day: Event Date_[time + timezone], e.g. Event Date_9AM PT. If no time or timezone is set yet, use
  Day Of Morning and flag it.
- Hours before: 1H Before, 2H Before
- At start time: Live Now
- After the event: 1D After, 2D After, or Day 1_8AM PT style where times and a timezone are set

Example:
1. VIP_no_Email_Instant Confirmation
2. VIP_no_Email_7D Before
...
8. VIP_no_Email_1D Before
9. VIP_no_Email_Event Date_9AM PT
10. VIP_no_Email_1H Before
11. VIP_no_Email_Live Now

## Core F · The check (before any sequence is called done)

- [ ] Every email has one job and one call to action, and no "reply" CTA
- [ ] Each email only mentions what its reader has seen and has (no VIP in the invitations; the Event Magnet™
      only once they have it)
- [ ] Every name, number, story and bonus traces to the person's documents; nothing invented
- [ ] Every date, time, link and deadline is a `[CAPS]` placeholder from Core D
- [ ] The Brand Voice pass: every banned word, `!`, emoji or dash their rules forbid is gone
- [ ] Subject, alt subject and preview on every email; emails named and numbered in send order (Core E)
- [ ] Read it out loud as the host. Anything they wouldn't say, change.
