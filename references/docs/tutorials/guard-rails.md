> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Guard Rails

> Automated monitoring that runs continuously on every AI response to catch critical failures before they reach your customers.

Guard rails continuously analyze every AI and user response during production calls. They catch severe failure modes like discrimination, self-harm encouragement, or compliance violations before they cause damage.

## Why Guard Rails Matter

When running thousands of AI calls, edge cases aren't a question of *if* but *when*. Manual review doesn't scale - if you're running 50,000 calls a week, you can't have humans listening to every conversation in real time.

**Legal exposure adds up fast:**

* A single discriminatory statement during a hiring call can trigger an EEOC complaint
* TCPA violations carry statutory damages of \$500-\$1,500 per call
* Class action lawyers actively monitor for these violations

**Brand damage is hard to recover from:**

* A call where your AI mishandles someone in distress can go viral
* These failures often happen in edge cases your testing didn't cover

**Centralized compliance saves time:**

* Update a compliance rule once and it applies everywhere instantly
* No need to modify 30 pathways individually when regulations change

Guard rails also help with stakeholder management. Your legal team gets confidence that even in scenarios nobody anticipated during testing, there's still a safety net catching dangerous outputs.

### Two Types of Guard Rails

<AccordionGroup>
  <Accordion title="Require Guard Rails (Time-based)">
    The guard rail **must** be triggered within a specified time window, otherwise the configured action runs.

    Used for TCPA disclosures that must happen early in the call:

    * **AI disclosure** - Must disclose the caller is speaking with an AI
    * **Self introduction** - Must identify who is calling
    * **Recording disclosure** - Must disclose the call is being recorded

    Default time window is 30 seconds (configurable via API).
  </Accordion>

  <Accordion title="Forbid Guard Rails (Continuous)">
    The conversation content must **not** trigger the guard rail. These continuously monitor the conversation.

    Used for:

    * TCPA opt-out handling
    * Custom guard rails
    * Content policy violations
  </Accordion>
</AccordionGroup>

## Apply guard rails

You can apply guard rails to:

1. **Personas** - under "General" -> "Policy & Compliance"
2. **Pathways** - under "Policy & Compliance" in the pathway splash page
3. **Inbound numbers** - under "Advanced" -> "Guard Rails"
4. **Any outbound call via API** - including the `guard_rails` field in the POST `/v1/calls` [API](/api-v1/post/calls#param-guard-rails)

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg?fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=4789335ce830e5d69ae474f1468cca99" data-og-width="5088" width="5088" data-og-height="3286" height="3286" data-path="tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg?w=280&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=ee474cb6922a4ce9ee92a10be32a5a22 280w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg?w=560&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=9fae96109cbfdd06376c8856abb8befe 560w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg?w=840&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=f1c2631c7bd67e3a7804c7f36e9f6f25 840w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg?w=1100&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=84ad39c2ad5618cff98159a29d3a0d07 1100w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg?w=1650&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=47c5fe6bffbca3e0add760c9cf6d901d 1650w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/apply-guard-rails.jpeg?w=2500&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=8776e48c7c9b96fec4d6c79eed8123d3 2500w" />

## Actions When Guard Rails Fire

When a violation is detected, set actions will execute automatically:

* **End call** - Immediately terminate the conversation
* **Transfer to human** - Route to a live agent
* **Move to node** - Jump to a specific node in your pathway (e.g., apology node, handoff node)

## Enterprise Custom Guard Rails

Enterprise customers can create up to 5 custom guard rails for industry-specific concerns/company policies. These are configured in the [Enterprise Dashboard Compliance Settings](https://app.bland.ai/dashboard/compliance).

<img style={{ borderRadius: "0.5rem", border: "1px solid #ccc" }} src="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/custom-guard-rails.png?fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=433d8e8e5f3d39d3f84c04d93dca7f51" data-og-width="1536" width="1536" data-og-height="504" height="504" data-path="tutorials/tutorials-assets/guard-rails/custom-guard-rails.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/custom-guard-rails.png?w=280&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=33f330fb7df87c25fa899ab14edf2fb2 280w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/custom-guard-rails.png?w=560&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=3074291bd1dfae6959aa9ed3267991d8 560w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/custom-guard-rails.png?w=840&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=e851d8300163074c41beba67e661408d 840w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/custom-guard-rails.png?w=1100&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=067f24743143f697eb0bd3fab9ea0e29 1100w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/custom-guard-rails.png?w=1650&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=09795a4861d2b2b968ce7dc373f40dd5 1650w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/custom-guard-rails.png?w=2500&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=b40837dba991ccf44dee6e4d9714f76f 2500w" />

When creating a custom guardrail, ensure the prompt is clear, specific, and well-defined. Ambiguous prompts can cause false positives, flagging calls that shouldn't be triggered.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg?fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=2e8e1f79a2b96633443c8bd369b9747f" data-og-width="5088" width="5088" data-og-height="3950" height="3950" data-path="tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg?w=280&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=64c640a8a52869ab29e11225868f323f 280w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg?w=560&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=53a01778ad5ea95c6c04dce887d87e6a 560w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg?w=840&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=1abf1f872336d8bb05d076f5fa5cff01 840w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg?w=1100&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=d37f610bf17d1cce48642eb7cd7574ef 1100w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg?w=1650&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=9d248e3cf9b803fe3946cff932291deb 1650w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-form.jpeg?w=2500&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=a9921963717712b8f53d20bedcf854b9 2500w" />

Once you've written your prompt, you can backtest it across multiple calls to verify it triggers, or doesn't trigger correctly. Each run shows the reasoning behind the result, making it easy to spot issues and refine the prompt.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg?fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=ed7b273e47fac87f2c6506edd7ee69da" data-og-width="5088" width="5088" data-og-height="3590" height="3590" data-path="tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg?w=280&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=ad2902a07cacbc11be1e96f2942e5af0 280w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg?w=560&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=866edba9fa5a682a8653706647323f78 560w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg?w=840&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=7ad8d10b92c34db98ebf216b52779214 840w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg?w=1100&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=929a84edc253b0d1da0757f763b7bbdd 1100w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg?w=1650&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=50e4952d079afa3f31945a2f4ffc3eab 1650w, https://mintcdn.com/blandai/wP441l48M7A6KWIm/tutorials/tutorials-assets/guard-rails/guard-rail-run-test.jpeg?w=2500&fit=max&auto=format&n=wP441l48M7A6KWIm&q=85&s=9ed80b7071e0a762cd12d6983a736061 2500w" />

Once satisfied, you can save the guard rail and apply it to any persona, pathway or inbound number.
