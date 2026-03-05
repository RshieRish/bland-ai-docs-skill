> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Memory

> Preserve context across conversations by enabling memory on your pathway or persona.

## Introduction

Memory lets Bland agents remember people across conversations—calls, SMS, and other channels—so interactions feel continuous and personalized. When someone reaches out again, your assistant already has context: who they are, what was discussed, and what’s left to do.

Key capabilities:

<CardGroup cols={2}>
  <Card title="Automatic contacts" icon="book-user">
    Bland creates and links contacts by phone number, email, or external ID—no manual setup.
  </Card>

  <Card title="Context that sticks" icon="split">
    Rolling summaries, structured facts, and open action items are maintained per contact and persona.
  </Card>

  <Card title="Cross-channel" icon="signature">
    The same contact is recognized across voice and SMS, with one coherent memory.
  </Card>

  <Card title="Per persona" icon="check">
    Enable memory on a pathway or persona; each keeps its own conversation history with the contact.
  </Card>
</CardGroup>

***

## How it works

1. **Enable memory** on a [pathway](/tutorials/personas) or persona (in the dashboard or via the API).
2. **Bland creates contacts automatically** when someone interacts—matched by phone number, email, or external ID.
3. **For each contact, Bland maintains:**
   * **Facts** — Structured information (name, preferences, account details, etc.)
   * **Summary** — A rolling summary of past conversations for LLM context
   * **Open items** — Action items or follow-ups (e.g. “Send prescription refill”, “Call back Friday”)
   * **Entities** — Tracked things like orders, appointments, or tickets when you use entity schemas
   * **Recent messages** — A sliding window of the latest exchange for handoffs and continuity

Memory is scoped **per contact and per persona** (or per agent number). So one person can have separate conversation histories with different agents or campaigns, and each stays consistent over time.

***

## Enabling memory on a pathway or persona

### Pathways

To enable memory for a **pathway**:

1. Open your pathway in the Bland dashboard.
2. In the top-right menu (next to **Send Call**), open the dropdown.
3. Check **Enable Memory** — "Remember previous conversations across all calls per user."
4. Save your pathway. From the next interaction onward, Bland will create and update contacts and their memory for that pathway.

<img style={{ borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} src="https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/EnableMemory.jpeg?fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=f06ca9a5c4343aa9d4274f01e5ba6ce8" alt="Pathway menu with Enable Memory checkbox" data-og-width="5088" width="5088" data-og-height="3336" height="3336" data-path="tutorials/tutorials-assets/memory/EnableMemory.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/EnableMemory.jpeg?w=280&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=6423fc860fe3fe4173a4006ac4a52e5a 280w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/EnableMemory.jpeg?w=560&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=1f894146e6c5162c3d4437228781a882 560w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/EnableMemory.jpeg?w=840&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=166625d13078de2cd85e3c0f86aef17b 840w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/EnableMemory.jpeg?w=1100&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=e89738281f4b811fb08679ab9fd5ac52 1100w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/EnableMemory.jpeg?w=1650&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=f5643bdca391eab1b965f6ac5da31247 1650w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/EnableMemory.jpeg?w=2500&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=fd55a8049214fd74b3be5df3f7473456 2500w" />

### Personas

To enable memory for a **persona**, go to the **Knowledge** tab for that persona and toggle **Memory** on.

Calls or conversations that use that pathway or persona will then automatically read and update the contact’s facts, summary, open items, and recent messages. No need to pass IDs or manage stores in your API calls for basic use.

To enable or disable memory **per pathway or persona version** (e.g. for testing a specific version), use the [Enable memory](/api-v1/post/memory-enable) API with `pathway_id` + `version_number` or `persona_id` + `version_id`, and `memory_enabled`.

***

## Viewing memory after a call

After a call (or SMS conversation) with memory enabled, Bland captures contact facts and entities from the interaction. You can view this in **Call Logs** (open a completed call and select the **MEMORY** tab) or in **SMS** logs under the **SMS** tab for that conversation.

Memory works **cross-channel** between calls and SMS: the same contact’s context is shared across voice and text. That allows hand-offs (e.g. from a call to follow-up SMS, or vice versa) and multiple touchpoints while keeping one coherent view of the contact.

The MEMORY tab shows:

* **Memory context** — What Bland had available for that conversation.
* **Changes made** — Contact facts (e.g. customer name, phone) and **entities** (e.g. appointments: date, time, service type) that were added or updated from the call or conversation.

<img style={{ borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} src="https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/MemoryCallLog.jpeg?fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=c9ecf243e92f9981452baca2910a7968" alt="Call log MEMORY tab showing contact facts and appointment entities for a completed call" data-og-width="5088" width="5088" data-og-height="3336" height="3336" data-path="tutorials/tutorials-assets/memory/MemoryCallLog.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/MemoryCallLog.jpeg?w=280&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=bb47da7b8338858fc4748607ef336d92 280w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/MemoryCallLog.jpeg?w=560&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=575e1336ffc05e9caf7bc76af059c76a 560w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/MemoryCallLog.jpeg?w=840&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=02ea86235e01176f17cd85b95bbd4c99 840w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/MemoryCallLog.jpeg?w=1100&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=56c631baefa1fef57c1fc1ee677e0e19 1100w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/MemoryCallLog.jpeg?w=1650&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=adcf7f1980bd967bb6fa053e03de0ac8 1650w, https://mintcdn.com/blandai/pYP6tbIjrWJBYiaW/tutorials/tutorials-assets/memory/MemoryCallLog.jpeg?w=2500&fit=max&auto=format&n=pYP6tbIjrWJBYiaW&q=85&s=c51070a7494bad0c59f1a8a92d40ed6a 2500w" />

For example, after a call with a customer named Joe who scheduled a roofing inspection, the call log’s (or SMS conversation’s) MEMORY tab might show contact facts like "Customer Name: Joe" and "Customer Phone: 816-500-7458", and entities such as "Appointment Inspection" with date, time, and service type. **Bland automatically retrieves this memory for subsequent interactions** with that contact—whether they're calls or SMS—so the assistant can reference what was already discussed and what's scheduled.

***

## Managing contacts and memory stores

Use the [Memory Stores](https://app.bland.ai/dashboard/memory) page in your Bland workspace to:

* See all contacts and their memory (summaries, facts, interaction history).
* Search and filter by phone number, summary, or agent.
* Inspect or edit summaries and metadata when needed.

Memory is organized by contact; each contact can have multiple “memories” (one per persona or agent number they’ve interacted with).

***

## Real-world example

Imagine a company running two separate flows:

* **Appointment scheduling** — Bland helps contacts book and reschedule appointments (inspections, consultations, follow-ups).
* **Support** — Bland handles open tickets, status updates, and troubleshooting.

With **memory enabled per pathway or persona**, each flow keeps its own context for the same contact. The scheduling assistant remembers upcoming appointments and preferences; the support assistant remembers ticket details and resolution history—without mixing the two. The same person can have one conversation about booking and another about a support issue, each with the right context.

***

## API and programmatic access

For building custom flows or reading/writing memory programmatically, use the [Contacts API](/api-v1/get/contacts) to list and manage contacts, and the memory endpoints to get or update context, summary, facts, and messages for a contact and persona (or agent). See the [Memory API reference](/api-v1/get/memory) for the full list of endpoints.

No need to pass or manage memory store IDs for normal use—enable memory on your pathway or persona and Bland handles the rest.
