---
title: WhatsApp Business API Cost in India: 2027 Rates Explained
description: WhatsApp Business API cost in India: Meta's per-message rates, 1,000 free service replies, provider fees, GST and a worked monthly example for a small business.
date: 2026-12-21
status: published
image: /assets/blog/whatsapp-business-api-cost-india/meta-pricing-docs.jpg
image_alt: Meta's developer page titled Pricing on the WhatsApp Business Platform, updated 15 December 2026
service: whatsapp-chatbots-automation
---

Meta charges Indian businesses per delivered message on the WhatsApp Business API: about 86 paise for a marketing message and 11.5 paise for a utility, authentication or service message, plus 18% GST. On top of that you pay your software provider a monthly or quarterly plan fee, and most providers add a small markup on each message.

For a small business sending a few thousand messages a month, the bill is usually a few thousand rupees. Two rules changed on 1 October 2026, and a lot of pricing articles still have the old ones.

## What Meta charges per message in India

Meta moved to per-message pricing in July 2025. You pay only for messages your business sends that actually get delivered. Messages your customers send you are free.

Every message you send falls into one of four categories:

| Category | What it's for | Rate in India (before GST) |
|---|---|---|
| Marketing | Offers, festival greetings, new arrivals, "we miss you" messages | ₹0.8631 |
| Utility | Order updates, appointment reminders, invoices, delivery alerts | ₹0.115 |
| Authentication | One-time passwords (OTPs) | ₹0.115 |
| Service | Normal replies to a customer who messaged you | First 1,000 a month free per number, then ₹0.115 |

These are from Meta's own INR rate card, effective 1 October 2026. Meta's notice for 1 January 2027 says the INR rates for messages to Indian numbers stay the same, so you can budget on these into 2027.

![Meta's developer page titled Pricing on the WhatsApp Business Platform, updated 15 December 2026](/assets/blog/whatsapp-business-api-cost-india/meta-pricing-docs.jpg "Meta's official pricing page for the WhatsApp Business Platform, December 2026. The INR rate card is linked further down the page.")

A marketing message costs about seven and a half times what a reminder costs. Meta, not you, decides which category a template falls into when it approves it. If you write an "order update" that ends with "Use code DIWALI20 for 20% off your next order", expect it to be classed as marketing.

## What changed on 1 October 2026

From November 2024 to September 2026, replies inside the 24-hour customer service window cost nothing. Since 1 October 2026, each business phone number gets 1,000 free service messages a month, and every one after that is charged at the service rate. The free 1,000 don't roll over.

The second change: for about a year, if a customer messaged you and you replied with a utility template (say, an invoice) within 24 hours, it was free. Since 1 October 2026 those are charged at the utility rate again.

For a busy clinic or a shop with a lot of WhatsApp traffic, this can add a few hundred rupees a month. For most small businesses, 1,000 free replies a month is plenty, but count your own before you assume it.

One more deadline if you already use the API: Meta requires Indian businesses to move their WhatsApp accounts to INR billing by 31 December 2026. From 1 January 2027, Meta says it will stop delivering messages from accounts of eligible Indian businesses that are still billed in other currencies. If your provider set you up in dollars, ask them about this now.

## The free window from click-to-WhatsApp ads

There is one case where Meta doesn't charge at all. If someone taps a Facebook or Instagram ad that opens a WhatsApp chat with you, and you reply within 24 hours, a free window opens for up to 7 days. Marketing, utility and service messages to that person during those 7 days are free.

If you already run Facebook or Instagram ads, sending them to WhatsApp makes the follow-up messages for those leads free. The ad itself still costs money.

## What your provider charges on top

Very few small businesses connect to Meta's API directly. You need software to send campaigns, see chats in a shared inbox and set up auto-replies, so you sign up with a provider (Meta calls them Business Solution Providers). AiSensy, Interakt, WATI, Gupshup and many others work this way.

They charge a plan fee (monthly, quarterly or yearly, depending on team size, chatbot features and integrations), and most also charge their own per-message rate, a bit above Meta's. On Interakt's pricing page in December 2026, the quarterly plans run from ₹3,499 to ₹10,499 plus taxes, and the marketing message price for Indian numbers is listed between ₹0.949 and ₹0.970. Meta's own rate is ₹0.8631.

![Interakt's pricing page showing quarterly plans from ₹3,499 to ₹10,499 and per-message costs for Indian numbers](/assets/blog/whatsapp-business-api-cost-india/bsp-plan-pricing.jpg "Interakt's public pricing page, December 2026. Compare the per-message costs at the bottom with Meta's rate card.")

A 10 paise gap looks like nothing until you send 10,000 marketing messages a month and it adds up to ₹1,000. The markup pays for software you need, so it's fair enough. Just compare it along with the plan price. If you send big campaigns, the per-message price will cost you more than the plan.

When you compare providers, ask these:

- What do you charge per message for each category, for Indian numbers?
- Is GST included in that figure, or added on top?
- Is there a setup fee or a minimum wallet recharge?
- Which features need the higher plan? (Chatbot flows and API access are often locked to the middle or top plan.)
- If I leave, can I take my number and approved templates with me?

## A worked example: one month for a small clinic

Say a clinic in Thane sees about 1,500 patients a month and wants to use WhatsApp for reminders, replies and one offer a month.

- Appointment reminders: 1,500 patients, 2 reminders each = 3,000 utility messages × ₹0.115 = ₹345
- Replies to patients: about 2,500 service messages. The first 1,000 are free, so 1,500 × ₹0.115 = ₹172.50
- One health check-up offer, sent to 4,000 past patients = 4,000 marketing messages × ₹0.8631 = ₹3,452.40

Meta's share comes to about ₹3,970. Add 18% GST and it's about ₹4,684. Then add your provider's plan fee and their markup.

That single monthly offer costs ten times more than all the reminders combined. To cut the bill, send fewer marketing broadcasts to people who actually want them. Don't touch the reminders, because they're what stop no-shows.

## Meta's built-in AI replies cost differently

Meta now sells its own AI agent for WhatsApp, called Meta Business Agent. It isn't charged per message at the rates above. Meta charges per token, which works out to roughly 4 to 5 US cents a reply by Meta's own estimate, or about ₹3.5 to ₹4.5. A normal service message is 11.5 paise.

It can still make sense if it saves a staff member's time. But if most of your questions are "what time do you open" and "where are you", a simple rules-based chatbot handles those as service messages at ₹0.115 each, or free within your 1,000.

## Do you even need the API?

Not always. The free WhatsApp Business app on your phone is fine if one or two people answer chats and you don't send bulk messages. It has quick replies, a catalogue, labels and an away message.

You need the API when:

- more than two or three people need to answer from the same number,
- you want automatic reminders, order updates or payment links sent from your software,
- you want to send offers to hundreds or thousands of customers who opted in,
- you want a chatbot that checks stock, takes bookings or answers from your own data.

If you are somewhere in between, start with the app and move when it starts to hurt. You may not even have to give the app up: Meta now lets a number that is already on the WhatsApp Business app connect to the API as well, so your phone keeps working while the software sends reminders. Messages you type in the app stay free. Not every provider supports this yet, so ask before you sign up.

When we take on [WhatsApp chatbots and automation](/services/whatsapp-chatbots-automation/) work, we sort a business's messages into Meta's four categories before building anything. That shows the monthly bill up front, and usually where it can be cut.

## FAQ

### Is there a setup fee from Meta?

No. Meta doesn't charge to create a WhatsApp Business account or to get templates approved. Any setup fee comes from your provider or the agency building your chatbot.

### Do I pay for messages that customers send me?

No. Incoming messages are free. You pay only for messages your business sends that get delivered.

### Is GST charged on WhatsApp API messages?

Yes, 18% GST is added to Meta's charges for Indian businesses. Providers usually show their prices "plus taxes" too, so check whether a quoted figure includes GST.

### Can I use my existing business number?

Usually yes. If the number is already on the WhatsApp Business app, many providers can now connect it to the API without taking it off your phone. If it's on the regular (personal) WhatsApp app, you'll need to move it to the Business app first or use a different number.

## Want a cost estimate for your business?

Tell us roughly how many customers you message each month and what you send them. We'll sort it into Meta's categories and give you a monthly estimate before you sign up with anyone. It's part of our [free audit](/contact/#audit), or you can message us on WhatsApp at +91 82916 49511.

Rates in this article are from Meta's [WhatsApp Business Platform pricing page](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing) and its INR rate card, checked on 20 December 2026. Meta can change rates on the first day of any quarter, with at least a month's notice.
