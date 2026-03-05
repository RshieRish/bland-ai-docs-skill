> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Citations

> Extract structured insights from post-call transcripts using custom schemas.

## Introduction

Citations allow you to define structured post-call analytics for enterprise use cases. By configuring schemas of variables and logic, you can automatically extract key information from call transcripts — no manual review required.

Potential use cases such as:

<CardGroup cols={2}>
  <Card title="Collect User Details" icon="user">
    Extract caller information such as names, contact info, preferences, or identifiers.
  </Card>

  <Card title="Track Transfers & Escalations" icon="phone">
    Monitor when calls are transferred, escalated, or handed off to other teams.
  </Card>

  <Card title="Confirm Issue Resolution" icon="circle-check">
    Determine whether a caller’s issue was addressed or remains unresolved.
  </Card>

  <Card title="Summarize Key Moments" icon="book-open">
    Capture important moments like intent, objections, or outcomes across conversations.
  </Card>
</CardGroup>

***

## Creating a Citation Schema

To get started, go to the **Analytics → Citations** tab in your sidebar.

Click **Create new schema** and give it a name and description.

From there, you'll enter the citation builder. Schemas are composed of:

* **Variables** — the data points you want to extract
* **Groupings** — optional collections of related variables
* **Conditions** — logic for flagging calls or setting output rules
* **Analysis** — an overview of schema-level performance and extraction metrics

***

## Defining Variables

The most essential step is defining the variables your schema should extract. These are the individual values or signals pulled from the call transcript.

Click **Add variable**, then provide:

* **Name** — a human-readable label
* **Description** — instructions for the LLM to understand and extract this value
* **Type** — the format of the extracted data

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_create.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=a685217576928db440dafc1c98bf2bcd" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Create Citation Variable" data-og-width="5088" width="5088" data-og-height="3342" height="3342" data-path="tutorials/tutorials-assets/citation_variable_create.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_create.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=6ad2e2232fd367c270e47f5f170f450d 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_create.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=803780f35881d68afaf54a2f52fe78b2 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_create.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=da0981678c1387107bb5d23a79f35457 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_create.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=f1651d2192b0ca867f07b91c8f48ac25 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_create.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=37e1108ece30c3b2c4d8823fbc9c5a1d 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_create.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=4a7f936b0c774273efdf2f7815f66e2b 2500w" />

Supported types include:

| Type     | Description                                                |
| -------- | ---------------------------------------------------------- |
| String   | Freeform text (e.g. “unhappy”, “San Francisco”)            |
| Number   | Any numeric quantity (e.g. ages, durations, dollar values) |
| Boolean  | True or False                                              |
| Array    | List of values (e.g. multiple products mentioned)          |
| Category | Used to extract a single value from a list of options      |

Once saved, variables will appear in the **Variables** tab.

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_table.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ed2e722bed07889753c7eb984e192bd7" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Citation Variable Table" data-og-width="5088" width="5088" data-og-height="3342" height="3342" data-path="tutorials/tutorials-assets/citation_variable_table.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_table.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=1f2015567719e488f62f65cfa73f7125 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_table.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=59ffaa5b429cf4baeacf1287cfa3d629 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_table.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ac6eaf2eef569e5fb3095f003f34e7c9 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_table.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=02f1cee28caa46a50f94823b649299d7 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_table.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=263629882b0af7f11001457610ec933d 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_variable_table.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=e1c62fd0b44d7ecb7367bc2f900b7339 2500w" />

***

## Optional: Groupings and Conditions

To better organize your schema, you can group related variables under a common theme.

Navigate to the **Groupings** tab and click **Add Grouping**. For example, you might group variables under:

* Demographics
* Call Outcomes
* Escalation Signals

The **Conditions** tab allows you to write logic that will capture variables based on the passing logic of others. For example, you might only want to capture certain variables if the user meets your specific criteria.

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_condition.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=7f671f54aca92951cc068f57c9f0a55c" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Citation Groupings" data-og-width="5088" width="5088" data-og-height="3382" height="3382" data-path="tutorials/tutorials-assets/citation_condition.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_condition.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=69c4f5143bbc2e4425b4baef0dc67de6 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_condition.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=eb360f0cca37b5d0ec7a94f9a02b2830 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_condition.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=7b8ab022de6f04a84a5893575b10c0a4 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_condition.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=e06e12c973591baf62f128983418d6ac 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_condition.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=93159e0384fc20a15ecd0439e268f359 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_condition.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=4c51d74391686970b9017ae505925ad9 2500w" />

***

## Analysis and Monitoring

Once your schema is used in live calls, visit the **Analysis** tab to view metrics:

* **Total Variables Extracted**
* **Average Extraction Rate**
* **Total Calls Processed**
* **Trends and Distribution Graphs**

You can filter by time ranges (e.g. Today, Last Week, Last 2 Months) and inspect specific performance metrics.

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_analysis.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=d3dfd977a402dc13416a1317e9f6452c" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Citation Analytics" data-og-width="5088" width="5088" data-og-height="3142" height="3142" data-path="tutorials/tutorials-assets/citation_analysis.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_analysis.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=3391f55844a735df73ded3af16543045 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_analysis.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=da84d3c3b1eb828412c9555b49a6ed06 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_analysis.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=adac12406b949965f3dd37fb58c67c59 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_analysis.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=f1fd5cbab191b8f248993ef3b847e359 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_analysis.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=a0f74c63a634694d00a05e24d1ec8e13 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/citation_analysis.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=fd8034f4e4e19a763c4604d40192ef8e 2500w" />

***

## API Integration

Citations can be included in your outbound or inbound calls using the `citation_schema_ids` parameter in the [Send Call](/api-v1/post/calls#param-citation-schema-ids) or [Update Inbound Number](/api-v1/post/inbound-number-update#param-citation-schema-ids) API endpoints.

### Webhook Integration Options

You have two options for receiving citation data via webhooks:

#### Option 1: Separate Citation Webhooks (Default)

Citations are sent in a separate webhook event immediately after processing. To enable this:

* Add `citations` to your webhook events in the [Send Call](/api-v1/post/calls#param-webhook-events) or [Update Inbound Number](/api-v1/post/inbound-number-update#param-webhook-events) API endpoints

#### Option 2: Delayed Post-Call Webhook with Citations

Delay the main post-call webhook until citations are processed, then receive all data (including citations) in a single combined webhook. To enable this:

1. **API Configuration**: Include `citations` in your webhook events
2. **Dashboard Setting**: Navigate to **Analytics → Citations** and toggle on "Delay post call webhook"

<img src="https://mintcdn.com/blandai/R3e4arMVgd__-ITg/tutorials/tutorials-assets/delay_post_call_webhook.png?fit=max&auto=format&n=R3e4arMVgd__-ITg&q=85&s=2994204b64a18e3a795372e360caf1b6" style={{ width: "60%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem", marginLeft: "5%" }} alt="Delay post call webhook toggle in Citations Settings" data-og-width="1054" width="1054" data-og-height="646" height="646" data-path="tutorials/tutorials-assets/delay_post_call_webhook.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/R3e4arMVgd__-ITg/tutorials/tutorials-assets/delay_post_call_webhook.png?w=280&fit=max&auto=format&n=R3e4arMVgd__-ITg&q=85&s=b10e01c7e81deeb5b5ccc90297611605 280w, https://mintcdn.com/blandai/R3e4arMVgd__-ITg/tutorials/tutorials-assets/delay_post_call_webhook.png?w=560&fit=max&auto=format&n=R3e4arMVgd__-ITg&q=85&s=5f87c09ac723b71f6c92ef3c355efddc 560w, https://mintcdn.com/blandai/R3e4arMVgd__-ITg/tutorials/tutorials-assets/delay_post_call_webhook.png?w=840&fit=max&auto=format&n=R3e4arMVgd__-ITg&q=85&s=5fd6091c4e6829ad989e4acb3ada606c 840w, https://mintcdn.com/blandai/R3e4arMVgd__-ITg/tutorials/tutorials-assets/delay_post_call_webhook.png?w=1100&fit=max&auto=format&n=R3e4arMVgd__-ITg&q=85&s=53faca4a4e750bcdfd75a5774c6c25b3 1100w, https://mintcdn.com/blandai/R3e4arMVgd__-ITg/tutorials/tutorials-assets/delay_post_call_webhook.png?w=1650&fit=max&auto=format&n=R3e4arMVgd__-ITg&q=85&s=ce0e0fe66b41c4d9fe35482b3c32def4 1650w, https://mintcdn.com/blandai/R3e4arMVgd__-ITg/tutorials/tutorials-assets/delay_post_call_webhook.png?w=2500&fit=max&auto=format&n=R3e4arMVgd__-ITg&q=85&s=7cc837d6e2b26996cc3a7bc8bacd2b69 2500w" />

> **Note:** Citations will only be processed on calls with a status of "completed". Calls that are unanswered, busy, or fail for other reasons will not generate citation data.
