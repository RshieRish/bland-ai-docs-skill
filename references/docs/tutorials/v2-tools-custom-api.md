> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Tools: Custom API Integration

> Create tools that call your own backend, internal services, or any HTTP endpoint.

## Introduction

The API integration lets you connect your AI agent to any HTTP endpoint. Use it when:

* You have your own backend API you want to call during calls
* You're integrating with a third-party service that isn't in the built-in list
* You need custom request formatting, headers, or authentication

This tutorial walks through creating a tool that saves call summaries to Bland's Prompts API. By the end, you'll understand how to:

* Create an API connection with a base URL and authentication
* Store API keys securely in the Secrets vault
* Configure request bodies with dynamic fields
* Capture and use response data

***

## Step 1: Create an API Connection

Before creating a tool, you need to set up a connection. This stores your base URL and authentication credentials, and can be reused across multiple tools.

1. Go to the [Tools Hub](https://app.bland.ai/dashboard/tools)
2. Click the **Integrations** tab
3. Find and click **API**
4. Click **Add Connection**

### Connection Details

**Connection Name** - Give it a descriptive name. For this tutorial, use "Bland API".

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=6194a20fe7d9440f24f2a3d994be6d1e" alt="Bland Connection Setup" data-og-width="1328" width="1328" data-og-height="838" height="838" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=ed998807f9f496fef23171914a66789e 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=d3c07c29c630e455866a631795e382a1 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=3fb331ed6b281f455167e09b9d4d17c3 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=80ae4b8d8551dc0167b7c2a525369f39 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=d036a6bb837b95c6057a6715f13fde93 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/BlandConnectionSetup.png?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=24108c6b3a9ba588a482053df625a1ef 2500w" />

**Base URL** - The root URL for your API. For Bland's API, enter `https://api.bland.ai`. When you create tools, you'll add the specific path (like `/v1/prompts`).

**Description** (optional) - Add notes about what this connection is for.

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=645ce390df616bf0791c518509fcaa31" alt="API Integration Config Settings" data-og-width="1335" width="1335" data-og-height="567" height="567" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=f2ff0f9c4851a1d66a6d737c94facc25 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=093fc28508544baf561f5b788a0fb54c 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=ca46352f4b86739d555329ea8a0eaf9d 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=79e8d9a5ce0020019b3408c60a2a5f0f 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=b28a41455a3ddd2c6a36f475cf14d69e 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_config_settings.png?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=490c77c39fadc49c6f5b4f33ca47e891 2500w" />

### Authentication

Choose how your API authenticates requests:

**Bearer Token** - For Bland's API, select this option. Your API key goes in the Authorization header as `Authorization: Bearer your-key`.

**API Key** - For APIs that expect a key in a custom header (e.g., `X-API-Key: your-key`).

**Basic Auth** - For APIs using username/password authentication.

**No Authentication** - For public APIs or when you'll handle auth in custom headers.

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=788976b5c9e8bd3677ca42d9acc043c4" alt="API Integration Authentication" data-og-width="1325" width="1325" data-og-height="871" height="871" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=08610cd81110ebc99a0fc67ee34fccdd 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=b729f0dd8238b2e12dab10e7478abf7f 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=fd82a79c83757e87ae1cd6c35288a149 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=9caaeb910ee24873f40ef59f773b3e25 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=2200f30f213fb01e9feec006d714921c 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_config_step_3.png?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=b05eddb2459d3483072d12f26f4d596d 2500w" />

### Setting Up Your Secret

1. Click **Select Secret** next to the auth type
2. Choose an existing secret from your [Secrets vault](/tutorials/secrets), or click **Create New**
3. For Bland's API, paste your API key from your [dashboard](https://app.bland.ai/dashboard)

Click **Connect** to save the connection.

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=6f3977da1c3d29fa37c3386426582e75" alt="API Integration Secret Setup" data-og-width="1320" width="1320" data-og-height="914" height="914" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=8043401d5c0c785c516fb96678bb719a 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=da29341c82e1bf6c95d381b89f19510a 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=7440c1ef3d1819f44ff9de9597a59d56 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=99d487f3b600f69a73baf6d40459d0be 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=f516af5fe670c86db313cf1155d79351 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integrtaion_step4.png?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=80bf8184c587088c00ec174042d04d3c 2500w" />

***

## Step 2: Create the Tool

In the Actions panel, click **POST** (or **GET** depending on your API) to open the Tool Builder.

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=7316cc6a784a6f7f222123a1584e30ae" alt="Actions Panel" data-og-width="1890" width="1890" data-og-height="542" height="542" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=d580b84c438f5c871d264a07f8147498 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=d9a78ac376459f0f050675dd1af20558 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=e6614469e94355ce037074c56dc74140 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=6e605ded891fbf0cf132bf4fca8392fb 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=d2ab7e0bba85e648e177ce7b3dd6632e 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/actions_pannel_API_integration.png?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=49c7b5793383e8995d8b7352e0e16893 2500w" />

***

## Step 3: Configure Prompting

The Prompting section tells your AI agent about this tool - what it does and when to use it.

### Tool Name

This is what your AI agent sees when deciding which tool to use. Make it descriptive and action-oriented.

**Good examples:**

* "Save Call Summary"
* "Check Order Status"
* "Submit Support Ticket"

**Bad examples:**

* "API Call"
* "POST Request"
* "Prompts Tool"

***

## Step 4: Configure Action Parameters

This section defines the HTTP request your tool will make.

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=7694d80727d01ccf61d93e72c4ab871a" alt="Action Parameters Configuration" data-og-width="5088" width="5088" data-og-height="3548" height="3548" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=b57bf16b89f1f28a275b4ef12097d6c9 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=a59a18c43da9cdbf62a5234a9a20914b 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=e04509d009d0d0072980400ff17824eb 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=58033dedb8443d2a07c7b0db68f8ecde 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=65dfeea7f81bb907699ed8b5bb0e714d 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/sample_API_integration_tool_config_action_params.jpeg?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=ad19c6f3bb435a89c1613e7c8a81c8fb 2500w" />

### URL Path

Enter the path for your API endpoint. This is appended to your connection's base URL.

For our prompts tool, enter: `/v1/prompts`

This combines with our base URL to make the full endpoint: `https://api.bland.ai/v1/prompts`

### Body (for POST requests)

Configure the request body by adding variables. Each variable becomes a field in your API request.

Click **Add Variable** to create a new field. For each variable, you provide:

* **Name** - The field name in your request body (e.g., `userName`, `prompt`)
* **Description** - Tell the AI what to extract from the conversation
* **Type** - String, Number, or Boolean
* **Required** - Whether the field must have a value

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=f3e1c1a38aa35369f8533477c3e71dc5" alt="Adding a Custom Variable" data-og-width="1032" width="1032" data-og-height="1016" height="1016" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=6502886ccf9ca8e17b84420b86c6f757 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=feaf0cc49c21415b2ec6a7de421336cb 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=4f5401678af8b93926cf0397bd24b096 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=3096ae0e90467a5b9e188bf5e3b6fc57 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=42d2772c9698349331bbc59711188c68 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/custom_variable_addition.png?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=465aeb2e632e2fb3fb6992509b6e4b82 2500w" />

**Writing good descriptions:**

* "The caller's email address"
* "A summary of the key points discussed in this call"
* "The product or service they're interested in"
* "Their preferred contact time"

**Tips:**

* Be specific about what to extract
* Mention the format if it matters ("email address in standard format")
* The AI only has access to what was said in the conversation

**How these variables work:**

* **In Personas** - The AI fills these fields automatically by extracting from the conversation
* **In Pathways** - These variables become fields in the Custom Tool node. You link pathway variables to them (variables you extracted in earlier nodes using Variable Extraction).

**Referencing variables in the body:**

Variables are referenced using `{{input.variableName}}` syntax:

```json  theme={null}
{
  "name": "{{input.userName}}",
  "prompt": "{{input.prompt}}"
}
```

***

## Step 5: Configure Response Variables

When your API responds, you can capture data from the response to use later in your pathway.

### Response Modes

**Capture Response** (recommended) - The tool waits for the API response and captures specified fields. Use this when you need to:

* Check if the request succeeded
* Get data back (like a confirmation number)
* Route your pathway based on the response

**Fire and Forget** - The tool sends the request but doesn't wait for a response. Use this when:

* You don't need confirmation
* Speed is critical
* The action is fire-and-forget

### Default Response Fields

Every response includes these fields (for POST requests):

| Field                       | Type    | Description                                  |
| --------------------------- | ------- | -------------------------------------------- |
| `ok`                        | boolean | `true` if status code is 2xx (top-level)     |
| `rest_api_post_status`      | number  | HTTP status (200, 400, 500, etc.)            |
| `rest_api_post_status_text` | string  | "OK", "Bad Request", "Internal Server Error" |
| `rest_api_post_data`        | object  | The full response body from your API         |

***

## Step 6: Using Tool Output in Pathways

After saving your tool, you can use it in pathways and make decisions based on the response.

### Adding the Tool to a Pathway

1. Open your pathway in the editor
2. Add a **Custom Tool** node
3. Select your tool from the dropdown
4. Connect it to your conversation flow

### Passing Pathway Variables to the Tool

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=d06d99f0c433acd585f16d0daf36275c" alt="Passing Pathway Variables" data-og-width="1256" width="1256" data-og-height="532" height="532" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=b9d13848c77f04d679dd7316c7cf27c3 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=be79cc08fe4d27aadb50946ebbbbdc51 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=9d7ef51546da142abe0fa69466bfdf94 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=b846180df9ec20bbe40b715e2de318ab 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=e30a0bf4d90df78656f32e4a7b6ddc28 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/pathway_fields_with_variable_filled_in.png?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=9b0a508437dd205fcb9afd0d31c54b79 2500w" />

### Response Pathways (Routing Based on Output)

After the tool runs, you can route to different nodes based on the response.

In the Custom Tool node, add **Response Pathways**:

| Variable               | Condition   | Value   | Then Go To        |
| ---------------------- | ----------- | ------- | ----------------- |
| `ok`                   | equals      | `true`  | Success Node      |
| `ok`                   | equals      | `false` | Error Node        |
| `rest_api_post_status` | equals      | `401`   | Auth Error Node   |
| `prompt_id`            | is not null | -       | Confirmation Node |

**Available Conditions:**

* `==` (equals)
* `!=` (not equals)
* `>` (greater than)
* `<` (less than)
* `>=` (greater than or equal)
* `<=` (less than or equal)
* `contains` (string contains)
* `!contains` (string does not contain)
* `is null`
* `is not null`

### Using Response Data in Dialogue

Reference captured variables in subsequent nodes:

In a dialogue node after the tool:

```
I've saved a summary of our conversation. The reference ID is {{prompt_id}}.
```

***

## Additional Configuration Options

These options aren't used in the tutorial above, but are available when your API requires them.

### Path Parameters

For dynamic endpoints where part of the URL changes per request, use angle brackets to define parameters in the URL path (e.g., `/v1/prompts/<prompt_id>`). Then add path params as key/value pairs below.

<img src="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg?fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=6d37ee0bfe2f731ee0cba17946a1d9f2" alt="Path Parameters" data-og-width="5088" width="5088" data-og-height="3548" height="3548" data-path="tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg?w=280&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=e99c9ddb478cd724f913150274a4048b 280w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg?w=560&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=536baa9f39191f819fc6ef9397462a51 560w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg?w=840&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=a92ed63017858cf30471933178ed3904 840w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg?w=1100&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=7fc3f702ba6d8ffda86231a552816f88 1100w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg?w=1650&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=ec601f01be10f5341b08be494ef7f4a3 1650w, https://mintcdn.com/blandai/eMZZxGXiNoq7OYzf/tutorials/tutorials-assets/v2-tools/Custom_API_Tutorial/api_integration_path_params.jpeg?w=2500&fit=max&auto=format&n=eMZZxGXiNoq7OYzf&q=85&s=f528dfd006cd83d28a15a9894d5c5a4a 2500w" />

**Input modes:** Manual or Linked. Agent Mode is not available for path parameters—extract the value as a pathway variable first, then link it here.

### Custom Headers

Add any headers your API needs beyond authentication. Click **Add Header** to add custom headers.

Example:

* `Content-Type`: `application/json`
* `X-Request-Source`: `bland-ai`
