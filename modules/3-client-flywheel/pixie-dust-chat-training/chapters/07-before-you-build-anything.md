# Chapter 7 · Before You Build Anything

> Status: draft 1 · 2026-12-05

## This chapter in one minute

- This is the same setup we build for our done-for-you clients. It's what turns the first conversations into early wins.
- Know how the pieces connect before you build any of them.
- Your value bomb captures their email and sends their result to HighLevel, and every DM link carries their contact ID.
- Tick every line of the setup before you spend a cent.

## How the pieces connect

Read this first. Every piece of the setup exists to make one of these five moments happen, so nobody falls through the cracks.

| When this happens | This runs | What it does |
|---|---|---|
| **Someone comments your keyword** | The comment auto-reply (Chapter 8) | Replies under the comment and sends Message 1, the A/B/C/D question |
| **They reply with a letter** | Workflow 1 (Chapter 8) | Sends Message 2 with your value bomb link, or your event invite for D |
| **They finish your value bomb** | Workflow 2 (Chapter 8) | Saves their email and result on their contact, starts the emails and tells you to send Message 3 |
| **You send Message 3 within 2 hours** | You, by hand | The small win and the path question: event, call or a yes in the DM |
| **They book a call** | Workflow 3 (Chapter 8) | Stops the follow-up and starts the booked emails |

> **No HighLevel?** Every one of these can be done by hand: you reply to comments, send the link and log results in your sheet. Start that way, and add the automations as the conversations grow.

## The setup checklist

| Set up | How | Why |
|---|---|---|
| **Your Pixie Value Bomb™ is live** | It loads on your own domain with the padlock, your booking link is set, and your own Meta pixel fires (check with Meta Pixel Helper) | The ads track visits, and nobody hits a broken page |
| **It captures the email** | A required email box just above the result button: "Where should we send your full breakdown?" The result still shows on screen straight away | Without it no emails are captured, so build this first |
| **It sends the result to HighLevel** | When they tap the result button, the tool sends their email, contact ID, constraint and answers to a HighLevel Inbound Webhook (Workflow 2) | Their result lands on their contact and starts the follow-up |
| **Every DM link carries the contact ID** | Send `yourdomain.com/tool?cid={{contact.id}}` in every DM | The email and the result land on the same contact as the DM |
| **Dragon Fire Ads™ is connected** | Log in at ads.coachlaunch.com and connect your Meta ad account, Facebook Page and Instagram | All three of your ad campaigns run from here |
| **Instagram is connected to your Page** | In Meta Business settings | Without it, Instagram Direct isn't available for your DMs |
| **Your tags exist** | [prefix]_src_comment, _src_dm, _link_sent, _completed, one _fix_ tag per constraint, _booked | You can see where every buyer came from and where people stop |
| **Your custom fields exist** | One for each number your tool returns, for example goal, gap, readiness and top-fix value | Every result becomes market research you can sort |

## Add the email box and the webhook

Go back to the chat where you built your value bomb and paste this, with your webhook URL from Workflow 2:

> **Paste this into your value bomb chat.** Add a required email box just above the result button, labelled "Where should we send your full breakdown?". When the button is tapped, still show the result straight away, and also send a POST request with JSON to [MY WEBHOOK URL] containing: email, cid (read from the page address, e.g. ?cid=123), the constraint they got, and every answer and number. Keep everything else the same and give me the whole file back.

## Create your tags and custom fields

1. **Tags:** in HighLevel go to Settings → Tags → Add Tag, and add each one. Pick a short prefix for this value bomb (we use lcc_).
2. **Custom fields:** Settings → Custom Fields → Add Field → Contact. Use a number field for numbers and single line for words.

The [Pixie HighLevel Builder](launch-kit.html#part-3) walks you through all of this, one click at a time.

## Your action

Finish the setup: the email box and webhook on your value bomb, your tags, your custom fields and your connected accounts. Tick every line of the checklist.
