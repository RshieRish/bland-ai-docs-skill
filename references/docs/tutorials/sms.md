> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Messaging

> Use SMS and RCS to create a personal contact that a user can call and text.

# Introduction

Messaging lets you create a personal contact that users can call and text. Use the same phone numbers for voice and SMS (and RCS when enabled), with one place to manage conversations and pathways.

<Info>
  **Enterprise feature** — Messaging (SMS and RCS) is available on Enterprise plans. Contact your Account Executive or [reach out to sales](https://forms.default.com/361589) for access.
</Info>

* **Pathway-driven replies** — Prompts with backchanneling and pauses are automatically stripped from messages so replies stay clean and professional.
* **Conversation lifecycle** — When a conversation ends, the agent stops responding. Restart by deleting the conversation or its messages in the [messaging dashboard](https://app.bland.ai/dashboard/sms), then start a new thread.
* **Pricing** — Each SMS message is [billed at \$0.02](/platform/billing#sms-billing) (inbound and outbound).

<CardGroup cols={2}>
  <Card title="Inbound + pathways" icon="phone-arrow-down-left">
    Attach a pathway (or prompt) to any number. Inbound messages are handled by your agent using the same logic as voice.
  </Card>

  <Card title="Outbound via API" icon="code">
    Send messages and manage conversations with the same [Send SMS](/api-v1/post/sms-send) and [Create conversation](/api-v1/post/sms-create) endpoints for SMS and RCS.
  </Card>

  <Card title="RCS support" icon="message">
    When your number has an RCS profile, Bland automatically uses rich messaging (verified profile, quick replies, cards) for supported recipients.
  </Card>

  <Card title="Sync with voice" icon="code-branch">
    Clone voice pathways for SMS and keep them in sync with the pathway merge tool so one flow powers both channels.
  </Card>
</CardGroup>

## RCS (Rich Communication Services)

Bland supports **RCS** so you can deliver rich, interactive messages—verified business profiles, suggested replies, action buttons, cards, and media—using the **same APIs and endpoints** as SMS. No separate integration is required.

* **Same endpoints as SMS** — Use the same send/receive and conversation endpoints; if your number has an RCS profile set up (via your Messaging Service), Bland automatically defaults to RCS when the recipient supports it.
* **Automatic content templates** — We generate RCS content templates from your pathways and conversation flow: quick replies, action buttons, and rich cards are derived from your node logic and messaging context so replies stay on-brand and on-path.

If you're interested in enabling RCS for your numbers, contact your **Account Executive** to get set up.

**What RCS looks like**

An RCS conversation can show a verified business profile, structured messages, and tap-to-reply options; your business profile can display verification and contact details.

<div
  style={{
display: "flex",
justifyContent: "center",
alignItems: "center",
gap: "1.5rem",
flexWrap: "wrap",
marginTop: "1.25rem",
marginBottom: "2rem",
padding: "1.5rem",
borderRadius: "0.75rem",
background: "var(--mint-bg-secondary, #f8f9fa)"
}}
>
  <div
    style={{
  width: "220px",
  height: "440px",
  borderRadius: "0.75rem",
  overflow: "hidden",
  boxShadow: "0 4px 14px rgba(0,0,0,0.08)",
  border: "1px solid var(--mint-border, #e9ecef)",
  flexShrink: 0,
  background: "var(--mint-bg-tertiary, #eef0f2)"
}}
  >
    <img style={{ width: "100%", height: "100%", objectFit: "contain", display: "block" }} src="https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSText.png?fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=d5ed6ce3fd56e92e8a9f40b967b713e8" alt="RCS conversation with suggested replies and action buttons" data-og-width="599" width="599" data-og-height="1289" height="1289" data-path="tutorials/tutorials-assets/rcs/RCSText.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSText.png?w=280&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=c0fb11f18c25e469d6114c1b93686bc7 280w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSText.png?w=560&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=b349a684031d652129c6f93718b15a34 560w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSText.png?w=840&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=9c2f765bbf80c09a922d11e5223422d7 840w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSText.png?w=1100&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=429977faffec45447c38f8c95f7945da 1100w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSText.png?w=1650&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=d0f5d4d7d84eaadcd1962aca5768da6e 1650w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSText.png?w=2500&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=d513eac4d1fcd5663389bd8c28a0abdf 2500w" />
  </div>

  <div
    style={{
  width: "220px",
  height: "440px",
  borderRadius: "0.75rem",
  overflow: "hidden",
  boxShadow: "0 4px 14px rgba(0,0,0,0.08)",
  border: "1px solid var(--mint-border, #e9ecef)",
  flexShrink: 0,
  background: "var(--mint-bg-tertiary, #eef0f2)"
}}
  >
    <img style={{ width: "100%", height: "100%", objectFit: "contain", display: "block" }} src="https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSProfile.png?fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=1624120c41d77827d489f4b8f0ed2934" alt="RCS business profile verified by Google" data-og-width="576" width="576" data-og-height="1296" height="1296" data-path="tutorials/tutorials-assets/rcs/RCSProfile.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSProfile.png?w=280&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=e5b86e299f550ad1f46357a60c997947 280w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSProfile.png?w=560&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=80af650f1714e402909725b965edb2e5 560w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSProfile.png?w=840&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=d934db7d33865f2106bd67406be9f0e0 840w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSProfile.png?w=1100&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=d9db6db5b905dcc38bb73dd8cf7a1a9e 1100w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSProfile.png?w=1650&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=3f9942bd86f3b8f3cfb1d1570f77e182 1650w, https://mintcdn.com/blandai/DxdRcGUXOZ0DvIAF/tutorials/tutorials-assets/rcs/RCSProfile.png?w=2500&fit=max&auto=format&n=DxdRcGUXOZ0DvIAF&q=85&s=8ef5ecb23a3664cbeb63b181e32649fc 2500w" />
  </div>
</div>

### Quick start

<CardGroup cols={2}>
  <Card title="Attach a pathway" icon="route" href="https://app.bland.ai/dashboard/sms">
    On the Messaging dashboard, configure a number with a pathway (or clone from a voice pathway). Inbound messages follow your pathway logic and your agent replies automatically.
  </Card>

  <Card title="Send via API" icon="code" href="/api-v1/post/sms-send">
    Use [Send SMS](/api-v1/post/sms-send) to send a message or start a conversation, or [Create conversation](/api-v1/post/sms-create) to create or resume with a specific pathway. Same endpoints for SMS and RCS.
  </Card>
</CardGroup>

# How to create a messaging contact

Visit the [Messaging page](https://app.bland.ai/dashboard/sms) and click **Configure SMS for Phone Numbers**.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_dashboard.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=0409a55c09f9d95a404b0c98966c2b9a" alt="Messaging dashboard with Configure SMS for Phone Numbers" data-og-width="3020" width="3020" data-og-height="1718" height="1718" data-path="tutorials/tutorials-assets/sms-images/sms_dashboard.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_dashboard.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6f8e6062be27002197fb9df1e07ed9ec 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_dashboard.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=3088ebc7a5e506ed7d4cc033ebc7261a 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_dashboard.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=62e19d8205f7249a1e043714857f6ee4 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_dashboard.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=00e43d4eff1bde02247fb36225770043 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_dashboard.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=001a93ec0e236510fef171611023633c 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_dashboard.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=d5095bc6e79ef7961bc1df442d762e46 2500w" />

Click any phone number you own, then click **Setup SMS**.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/phone_num_setup.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=21ad50219444a213d1380c34fe50580c" alt="Phone number Setup SMS option" data-og-width="2916" width="2916" data-og-height="1314" height="1314" data-path="tutorials/tutorials-assets/sms-images/phone_num_setup.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/phone_num_setup.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=36050c5649a87d8b7a7e610cd7b77164 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/phone_num_setup.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=20cccad66094364bb788e768bdd3e019 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/phone_num_setup.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6a83b651e63b27cd240acc0d1ab2560f 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/phone_num_setup.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=53912c168563f974f73577062046b9c0 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/phone_num_setup.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=cc583462c87121962efd186c37ad4d03 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/phone_num_setup.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=739f228e2f5072e2585d75699d5c9705 2500w" />

You can set up a number with either a prompt or a pathway, similar to configuring your phone number for inbound calls.

Once saved, a toast appears so you can receive a test SMS from the number.

<Tip>
  **First-time setup** — New numbers can take a few minutes to be added to the carrier's registry. If you don't receive a test SMS right away, wait a few minutes and try again.
</Tip>

You can manage your messaging conversations from the dashboard.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_chat.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=36e8740492dca15d7b46f7f30b582d23" alt="Messaging conversation view" data-og-width="2920" width="2920" data-og-height="1712" height="1712" data-path="tutorials/tutorials-assets/sms-images/sms_chat.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_chat.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=f6754a60d5ad340863feebf298f3d1c0 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_chat.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=528d5c8b00d53723498e12a969716962 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_chat.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=babddd97d4fb7660746ce1e069c60e5e 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_chat.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=4c4fbcd355a03f27abfc75a1597a0155 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_chat.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=cc49b7eedea1680d49c32760f039acbc 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_chat.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=841dc485f5af229b8f173c799b98f210 2500w" />

## Using an existing voice pathway for messaging

If you have an existing voice pathway and want a similar setup for messaging, create an SMS pathway by cloning from that pathway's page: click **Clone current pathway**.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_pathway.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=7c49243aa5761270a6fea01d070f727c" alt="Clone current pathway for SMS" data-og-width="2916" width="2916" data-og-height="1724" height="1724" data-path="tutorials/tutorials-assets/sms-images/sms_pathway.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_pathway.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6875ee1a0f95e3a950c186b6639adbb5 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_pathway.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6d595e5f9a650dc120caf6bb859b82f4 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_pathway.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ed1e59a0772512ea129abdc9c82fa7de 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_pathway.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=8ad753379b70561d1a8c8bb31e6cccbf 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_pathway.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=18ef3162ac04ca54a388f2b9fbd5f4af 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sms_pathway.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ddd648988bf63c983a4edbe1efc5f266 2500w" />

To link an inbound number to your SMS pathway, click **Set Inbound Number to SMS Pathway**.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/inbound_dropdown.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=3c3611f7ac8e2d48de4360a8b0676cf0" alt="Set Inbound Number to SMS Pathway" data-og-width="2864" width="2864" data-og-height="1040" height="1040" data-path="tutorials/tutorials-assets/sms-images/inbound_dropdown.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/inbound_dropdown.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=604a7d88830ce27924ae7f36195acaf8 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/inbound_dropdown.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=932627053943397ec37d2d26f0fadc01 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/inbound_dropdown.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=759a44d36f81a5b8603703b3b8a40d82 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/inbound_dropdown.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=e30d717452f100aeaa010985b05324ff 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/inbound_dropdown.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=2a574ec52b3effd6e990833d1dc0fbe1 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/inbound_dropdown.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=433e4cf13637df977f596f699533a88f 2500w" />

When testing your SMS pathway, send a test SMS to the number and view pathway logs from the pathway page—iterate the same way you would for a voice pathway.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/pathway_ui.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c31193f9d58f7159439dfd333c5e7804" alt="Pathway logs for SMS testing" data-og-width="3022" width="3022" data-og-height="1716" height="1716" data-path="tutorials/tutorials-assets/sms-images/pathway_ui.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/pathway_ui.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c55372f3f8e94d093d345addcca4af81 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/pathway_ui.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=e408d3a567bda43d472055861fc74ace 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/pathway_ui.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=20dc82beba3c48c7494b1f7eca96b968 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/pathway_ui.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=5ca1fdf7965230eeeefa73954ce317df 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/pathway_ui.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b0c4a0822126cfc4a3140b531fbd38b6 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/pathway_ui.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c1e6d21c060bcaaa13c18c498696e919 2500w" />

## Merging changes between voice and SMS pathways

If you change your voice pathway and want those changes in your SMS pathway (or the other way around), you can merge them.

Click the **Sync** button.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sync.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=276cf108601083e243ba0f7d9dcc3fac" alt="Sync button to merge pathways" data-og-width="710" width="710" data-og-height="176" height="176" data-path="tutorials/tutorials-assets/sms-images/sync.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sync.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=7214d293d1471aacfd0c1e7b8fac66dd 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sync.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=d98109f6650c47fcfa9b16c7d8f5dc41 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sync.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=243d3ddef0f57412aa4652a661f49c75 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sync.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=7320df62cf81f0fe9187b74a70c777da 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sync.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=cdcfa63a88c458a6c78671a9cc6bbf80 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/sync.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=8b95bcc1fd828bd5659dd11f379dd3a2 2500w" />

A modal opens so you can select the pathway to merge from.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/compare.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=260a523c1ddf097a97065ab09ff35f38" alt="Compare pathways to merge" data-og-width="2910" width="2910" data-og-height="1604" height="1604" data-path="tutorials/tutorials-assets/sms-images/merge/compare.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/compare.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=e13c9cd924f199a7e368224babbbc484 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/compare.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=d7fca23ab11d994cdd9cfa9b3c2a2874 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/compare.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c0417fde6fe1a2f2fc5ac3e110e00caa 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/compare.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=69f7ad4c91df9149ae327238477aac84 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/compare.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=4a1b15295968747f9591ba45fa193b9b 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/compare.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b7976aeff6e0fb61ba71e50a153f262e 2500w" />

You can see the differences between the two pathways and choose the SMS pathway, the voice pathway, or a custom edit for the node, pathway label, or global prompt.

You can resolve conflicts for:

**Global prompts**

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/globalprompt.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=9b8a8804cce0a53a48e31eac570d6d92" alt="Merge global prompt conflict" data-og-width="2910" width="2910" data-og-height="1606" height="1606" data-path="tutorials/tutorials-assets/sms-images/merge/globalprompt.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/globalprompt.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=3b3f275d0cc6d11124bdd7f20c3fe8cd 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/globalprompt.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=189f1801710715d265224f865e22f83b 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/globalprompt.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=65b1161f54eedc174e91e9af6ea4e16f 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/globalprompt.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=e0a497e17c871f2d06cfaaeef2fea249 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/globalprompt.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=8f024f2934a5196ff68aacd1dd5424fd 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/globalprompt.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ea637ff0475439aa75f73606b008df3a 2500w" />

**Nodes**

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=9507229fe860be3780e321ab934eaabb" alt="Merge node conflict" data-og-width="2908" width="2908" data-og-height="1606" height="1606" data-path="tutorials/tutorials-assets/sms-images/merge/node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=53e1b763e4c50b74b3b7106580be0275 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=5c308d7449a659b3442fd5300906c9ba 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ca855b9b38724dd12a82d84446ca2609 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=eaf82024927bd518beb91e8d4998e21d 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1b162176006e37753628fbbf66c26f52 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=9ecbcaebdbc653d1c97d5e617ef5b14b 2500w" />

**Pathway labels**

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1d799abf76d7501f88c644adf8c32213" alt="Merge pathway label conflict" data-og-width="2920" width="2920" data-og-height="1616" height="1616" data-path="tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6d1b72fb845e36498fd4395a69917a25 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b8732e148994a18345402614dbb674c5 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c75d542ffe7916b03d791ba0f759be95 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=093caa7a101a0889e1157453ad0e9702 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=643c0d718403e52a671b653176d09da3 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/pathwaylabel.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=539fe3217097b949b327d5266d2408d0 2500w" />

Finally, review the summary of changes that will be applied.

<img style={{ borderRadius: "0.5rem", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/summary.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=d764e8e3916ecfc8747eea602c5c4e75" alt="Merge summary" data-og-width="2944" width="2944" data-og-height="1634" height="1634" data-path="tutorials/tutorials-assets/sms-images/merge/summary.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/summary.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=9ef949cc674e76a4d16cb553b3ba5f63 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/summary.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1e4b6ad28fb2cd4206b243d35340e6a4 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/summary.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b8c5356e743309a325c2b47217dad63a 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/summary.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=84a314e1aa8f213177879b0173c1f54c 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/summary.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=bbd1580966c57eb2a2a4c6f59bdebeae 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/sms-images/merge/summary.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=3e93ef8e0fef2a95da07c9a07ee791d5 2500w" />

After you confirm, the changes are applied so you can keep your SMS and voice pathways in sync.

## BYOT & A2P

In the United States, all phone numbers used for SMS must be registered with an A2P (Application to Person) campaign.

Each number must be linked to a Twilio Messaging Service SID to send and receive SMS. Numbers purchased from Bland are linked to a Messaging Service SID automatically.

For bring-your-own (BYOT) numbers, the ability to set up your own A2P campaign in Bland is coming soon. Until then, set up your A2P campaign with Twilio and pass the Messaging Service SID when configuring your SMS number in Bland.

## API reference

Use these endpoints to send messages, manage conversations, and configure numbers. All work for both SMS and RCS.

<CardGroup cols={2}>
  <Card title="Send SMS" icon="paper-plane" href="/api-v1/post/sms-send">
    Send a message or start a conversation. Optionally pass a pathway ID to drive the reply.
  </Card>

  <Card title="Create conversation" icon="comment" href="/api-v1/post/sms-create">
    Create or resume a conversation with a specific pathway, node, and version.
  </Card>

  <Card title="Conversations" icon="inbox" href="/api-v1/get/sms-conversations">
    List and retrieve conversations; patch or delete as needed.
  </Card>

  <Card title="SMS numbers" icon="phone" href="/api-v1/get/sms-numbers">
    List numbers with SMS (or WhatsApp) configuration for your org.
  </Card>
</CardGroup>

For webhooks, delivery status, and number updates, see the **Messaging** section in the [API Reference](/api-v1/get/sms-numbers).

## Coming up

* A **Transfer Chat** node for messaging, replacing **Transfer Call** so you can transfer to an agent from an SMS conversation.
* A2P campaign setup within Bland.
* Batch sending for SMS.
* Messaging-specific analytics.

## Related

* [Conversational Pathways](/tutorials/pathways) — Build the flows that power your messaging and voice agents.
* [Memory](/tutorials/memories) — Cross-channel memory so the same contact is recognized across calls and SMS.
* [Billing](/platform/billing#sms-billing) — SMS pricing and usage.
