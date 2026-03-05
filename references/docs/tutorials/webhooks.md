> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Webhooks

> Configure outbound API requests inside your pathways using the webhook node.

## Introduction

The webhook node enables outbound API requests to external services during a live call. It can be used to retrieve data, trigger workflows, or pass information to third-party systems.

To add a webhook node:

* Open your pathway
* Click **New Node** in the top left
* Select the **Webhook** icon

***

## Node Configuration

Once added to your pathway, the webhook node includes several configuration options:

<img src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.jpeg?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=86adc7f7ea261df1b5974b5d33c6cbb8" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Webhook Node" data-og-width="5088" width="5088" data-og-height="3364" height="3364" data-path="tutorials/tutorials-assets/webhook_node.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.jpeg?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=455111f436d08af23a9ebfd10a72748d 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.jpeg?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=856ed045dd2823833c69e50fe288a0f6 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.jpeg?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=0071c01cdf8ef25e6fad95bdf9ad2b78 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.jpeg?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=db0cb72336ba996a461730dbc59739b4 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.jpeg?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1efd36bf417cb6753c90ebc5370a5330 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.jpeg?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=75ec550309a1bfc19a6b58764cd0b80f 2500w" />

### 1. Extract Call Info into Variables

* When enabled, this mirrors the variable extraction behavior found in other default nodes.
* Based on the conversation up until the point of this node, variables will be extracted based on their name and description.

<img src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_variable_extraction.jpeg?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=54312c576af7ad7229af4acc257e16c7" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Webhook Node Extract" data-og-width="5088" width="5088" data-og-height="3318" height="3318" data-path="tutorials/tutorials-assets/webhook_variable_extraction.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_variable_extraction.jpeg?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ce5790af2d01a5f574f721174b4c9686 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_variable_extraction.jpeg?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=e26ac4edf4b4648672fb05741d059bf9 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_variable_extraction.jpeg?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a09f9dc1d4192ba5a232b1eccbdc14f2 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_variable_extraction.jpeg?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=39dba93657e19d997911c2209ca20240 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_variable_extraction.jpeg?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=157b5ffd092c2049550d602d0995960e 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_variable_extraction.jpeg?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=50028dd62e52e9bbb08574b9c7dba992 2500w" />

In the above example, the variables `user_name` and `user_interested` are being extracted from the conversation. Up until this node, the objective was given to the agent to discuss the user's basic information and their availability. Based on what was discussed, the agent will extract the user's name, along with a True or False value based on whether the user is interested in a follow up meeting.

These variables can then be included in the webhook. Here is an example body:

```json  theme={null}
{
  "name": "{{user_name}}",
  "interested": "{{user_interested}}"
}
```

### 2. Webhook Configuration

This section defines how the outbound request is sent:

#### Request Type

Choose HTTP method (GET, POST, etc.)

#### URL

The endpoint of the external service.

The URL may include query parameters. For example:

`https://api.example.com/users?id=123&type=new`

These query parameters can also be interpolated using variables captured throughout your pathway. For example:

`https://api.example.com/users?id={{user_id}}&type={{user_type}}`

#### Authorization and Headers

Authorization can be configured as:

* None: No Authorization header is included.
* Bearer: Use this option to authenticate with a bearer token. (Only input the raw token — the Bearer prefix is automatically added)
* Basic: Authenticate with a username and password in base64 format.

Headers and auth tokens can reference [Bland Secrets](/tutorials/secrets) for secure credential management.

#### Body

Compose a payload for your requests.

The body can include static values or variables captured throughout your pathway. For example:

```json  theme={null}
{
  "name": "{{user_name}}",
  "interested": "{{user_interested}}",
  "service": "consultation"
}
```

In addition to the custom variables you create throughout your pathway, you also have access to Bland's built-in variables:

<AccordionGroup>
  <Accordion title="Built-in Variables">
    * `{{phone_number}}` - Always the other party's number
    * `{{timezone}}` - The timezone of the other party’s `{{phone_number}}` (ex. America/New\_York).
    * `{{country}}` - The country code (ex. US)
    * `{{state}}` - The state or province's abbreviation (ex. CA for California)
    * `{{city}}` - The full city name, capitalized
    * `{{zip}}` - The zip code
    * `{{call_id}}` - The unique ID of the current call
    * `{{now}}` - Current time in the call's timezone
    * `{{now_utc}}` - Current time in UTC format
    * `{{from}}` - The outbound number in E.164 format
    * `{{to}}` - The inbound number in E.164 format
    * `{{short_from}}` - outbound number with country code removed
    * `{{short_to}}` - inbound number with country code removed
  </Accordion>
</AccordionGroup>

### 3. Advanced Settings

* **Timeout**: Maximum wait time before considering the request failed
* **Retries**: Number of retry attempts on failure
* **Reroute through server**: Rerouting through the server helps prevent CORS issues. Disable only if you're experiencing problems with the rerouted requests.
* **Test API Request**: Send a live test request and view raw response or errors

***

## Response Data Mapping

If the webhook returns a JSON response, you can extract specific values into variables for use in subsequent nodes:

* Enable **Response Data**
* For each value to extract:

  * Define a **Variable Name** (single string, e.g. `user_id`)
  * Provide the **JSON Path** (e.g. `$.data.id`)
  * Optionally add a **Description** for additional context

***

## Pathway Routing After Response

Define where to route the agent based on the webhook result:

* This allows conditional routing based on status codes or outcomes.
* Example: route to different nodes if response status is 200 vs. 500.

> Note: Every webhook node requires a route for default API Request Completion before saving for the first time.

> **Important**: Routing based on response HTTP codes can only be done if Response Data is enabled. If response is disabled, the webhook will act asynchronously because no response is expected.

Pathways are evaluated from top to bottom, and each condition can overwrite the previous result:

* If the first pathway to follow points to node "a" and evaluates to true, the next node is set to "a".
* If the second pathway to follow points to node "b" and also evaluates to true, it will overwrite the previous result — the next node will now be "b".

In the following example, if the variable "logged\_status" extracted from the webhook response is "confirmed", the agent will evaluate the first condition to true. It will then evaluate the second condition to true. Since we overwrite and save the last true pathway, the agent will go to the End Call node.

<img src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_after_webhook.jpeg?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=11e10c4c8e1f415f62e6e1ee16b536ed" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Webhook Pathway Routing" data-og-width="5088" width="5088" data-og-height="3292" height="3292" data-path="tutorials/tutorials-assets/pathway_after_webhook.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_after_webhook.jpeg?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=7aa85161a140427efcb40e7d3a315704 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_after_webhook.jpeg?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=d395c516fc1499fa595a0682daf5837d 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_after_webhook.jpeg?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=3633ba52597ff8dc2bb81006a1cf1530 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_after_webhook.jpeg?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=315a7804b676c3832f2ea15878541e08 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_after_webhook.jpeg?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b8becb0a4c78807b0d84542a866cb66b 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_after_webhook.jpeg?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=5ef5858773c9b220ffa736f960fc6901 2500w" />

After all conditions are evaluated, the last true condition determines which pathway is followed.

> Important: If any pathway uses **API Request Completion (Default)**, and it evaluates to true, it will take precedence and override all other conditions.

***

## Speech During Webhook

Enable the agent to speak while the webhook is processing:

* Useful for avoiding awkward silences during longer API requests
* Example speech: *"One moment while I look up your information."*
* This speech can be static text or AI-generated based on prompting.
