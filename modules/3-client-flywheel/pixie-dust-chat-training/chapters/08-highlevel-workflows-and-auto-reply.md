# Chapter 8 · HighLevel Workflows and Auto-Reply

> Status: draft 1 · 2026-12-05

## This chapter in one minute

- Three workflows do the follow-up: their answer → your value bomb, their result → their contact, and booked.
- The comment auto-reply replies in public and sends Message 1. You need one for Instagram and one for Facebook.
- Your nurture emails run from Workflow 2.
- Nothing goes live until you've tested it from a personal account.

## How to build any workflow

In HighLevel go to Automation → Workflows → Create Workflow → Start from scratch. Click Add New Trigger, then the + under it to add each action. Name it, Save, and only switch it to Publish after you've tested it.

## Workflow 1 · Their answer → your value bomb

1. **Trigger:** Customer Replied, filtered to the Instagram and Facebook channels.
2. **If/Else branch** on their reply (A, B, C or D). Answer A, B or C: send the matching Message 2 with your value bomb link (with ?cid={{contact.id}}) and add _link_sent. Skip this if a Send Message ad's automated response already sent it.
3. **Answer D:** send the D version of Message 2, your event invite. No tool.
4. **No result after 20 hours:** send your one follow-up DM, inside Meta's 24-hour window from their last message.

## Workflow 2 · Their result → their contact

1. **Trigger:** Inbound Webhook. Copy its URL into your value bomb (Chapter 7), then finish the tool once yourself so HighLevel can see the fields it sends, and map them. Check your plan: this can be a paid trigger charged per run.
2. **Find the contact** by the contact ID. No ID (they found the tool without a DM)? Find or create them by email.
3. **Update the contact:** email and your custom fields.
4. **Add tags:** _completed and the matching _fix_ tag.
5. **Start your email follow-up** (finished, not booked).
6. **Add an Internal Notification** (email or SMS to you or your team), so a person sends Message 3 within 2 hours.

## Workflow 3 · Booked

1. **Trigger:** Customer Booked Appointment, on your call calendar.
2. **Add _booked,** use Remove From Workflow to take them out of Workflow 1 and the not-booked emails, and start the booked emails.

## Your email follow-up

Build it as a workflow started by Workflow 2: a Send Email action, then Wait 1 day, then the next email, seven times. Your booked emails start from Workflow 3. The emails themselves come from the Pixie DM Script Builder (Chapter 6).

## The comment auto-reply

Name it "[Tool] Comment [KEYWORD] (Instagram)".

1. **Trigger:** Instagram Comment(s) On A Post. Select your three posts, set the keyword filter to contains [KEYWORD], first-level comments only.
2. **Action 1:** reply publicly to the comment: "Just sent it to your DMs. Check your Requests folder if you don't see it." Write two or three versions so they don't all look the same.
3. **Action 2:** send the private reply with Message 1 (the A/B/C/D question). Meta allows one private reply, within 7 days of the comment, so it's never the link.
4. **Action 3:** add a tag, so you can count where people came from.

Copy the workflow for Facebook and change the trigger to Facebook Comment(s) On A Post. The Facebook trigger doesn't cover Instagram, so you need both.

## Test before anything goes live

> **The full test.** From a personal account, comment your keyword on both apps: the public reply appears and Message 1 arrives (on Instagram it lands in Requests). Answer A, get the link with your contact ID in it, finish the tool, and check your email and result land on the same contact.

- ✕ Switching a workflow to Publish because it looks right.
- ✓ Test it end to end from a personal account first.

## Your action

Run the Pixie HighLevel Builder (Part 3) to build and test Workflows 1, 2 and 3, your email follow-up and the comment auto-reply.
