> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Tools

> Give your AI agent the ability to take actions during live calls.

## What Are Tools?

When your AI phone agent talks to a caller, it can do more than have a conversation. It can take real actions during the call:

* Schedule a meeting on Cal.com when a caller wants to book time
* Create a contact in Salesforce when someone provides their info
* Send a Slack message to notify your team about an interested lead
* Call your own API to check order status or update a database

These actions are called **tools**. A tool is something your agent can do when the conversation calls for it.

***

## Custom Tools (Legacy) vs Tools

If you've used Bland before, you may have used **Custom Tools** (now legacy). Here's how the new Tools compare:

| Feature           | Custom Tools (Legacy)       | Tools                                |
| ----------------- | --------------------------- | ------------------------------------ |
| Configuration     | Raw JSON, manual HTTP setup | Visual Tool Builder                  |
| Integrations      | Build everything yourself   | Pre-built integrations + custom API  |
| Authentication    | Manual header configuration | Managed OAuth and API keys           |
| Field Input       | Static values only          | Agent Mode, Linked Mode, Manual Mode |
| Response Handling | Manual parsing              | Visual response variable extraction  |
| Pathway Variables | Not supported               | Link variables to tool inputs        |
| Tool Logs         | None                        | Execution logs per tool              |

***

## How Tools Work

Every tool has four sections:

**1. Integration Configuration** - Which connection and action to use (Salesforce → Create Contact, API → POST, etc.)

**2. Prompting** - When the AI should use this tool and what it says during execution

**3. Action Parameters** - The data the tool needs (fields, values, how to get them)

**4. Response Variables** - What to capture from the result and how to use it

You create a connection once, then build multiple tools using that connection. For example:

**One Salesforce connection** could power:

* A "Create Contact" tool
* A "Create Lead" tool
* A "Create Opportunity" tool

**One API connection** to your backend could power:

* A "Check Order Status" tool
* A "Update Customer Record" tool
* A "Submit Support Ticket" tool

***

## The Tools Hub

All tool management happens in the [Tools Hub](https://app.bland.ai/dashboard/tools). Four tabs:

**Tools** - Your created tools. Each tool shows its connection and status.

**Connections** - Your authenticated links to services.

**Integrations** - Browse available integrations and create new connections.

**Analytics** - Execution logs, error rates, and performance metrics.

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tools-hub.jpeg?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=88727ba5da276c615cc2be411e55e2bb" alt="Tools Hub" data-og-width="5088" width="5088" data-og-height="3646" height="3646" data-path="tutorials/tutorials-assets/v2-tools/tools-hub.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tools-hub.jpeg?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=260ef4e26399671bd45c417b2b96731d 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tools-hub.jpeg?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=f7facaa658c410f2adfd8fbd1bcedff5 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tools-hub.jpeg?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=c324d86266770b8de509479e11a4c72f 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tools-hub.jpeg?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=06893e54610af9f2a71eee3b1cdda301 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tools-hub.jpeg?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=3f450bf54cc4d252354c2a17f84b31dd 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tools-hub.jpeg?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=3995078a1c3ca8bebbb90ae57f309c29 2500w" />

***

## Creating a Tool

**Set Up a Connection** - Connect to the service your tool will use. For third party integrations, sign in with OAuth. For custom APIs, configure your endpoint and authentication. You only do this once per service.

**Choose an Action** - Each connection offers specific actions. Cal.com has Schedule Meeting and Get Available Times. Salesforce has Create Contact, Create Lead, Create Opportunity. Your API connection has GET and POST to any endpoint.

**Configure the Tool** - The Tool Builder has four sections. Integration Configuration selects your connection and action. Prompting tells the AI when to use the tool and what to say. Action Parameters define what data the tool needs. Response Variables capture data from the result.

**Add to Pathway** - Use the tool in your conversational pathway. Route based on results - success goes one way, errors another.

**Tutorials:**

* [Integration Tools](/tutorials/v2-tools-built-in) - Cal.com, Salesforce, Slack, and others
* [Custom API Integration](/tutorials/v2-tools-custom-api) - Your own endpoints and custom APIs

***

## Tools with Personas

When you add a tool to a Persona, the agent decides when to use it and fills in the parameters automatically.

### How It Works

1. Add your tool to the Persona's tool list
2. The agent reads the tool's prompt to know when to use it
3. When triggered, the agent fills Agent Mode fields from the conversation
4. Linked Mode fields use system variables automatically
5. Manual Mode fields use the static values you set

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/personas-tool-list.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=1b9ec3460c65711559ff8049750c2d1e" alt="Persona Tool List" data-og-width="1914" width="1914" data-og-height="984" height="984" data-path="tutorials/tutorials-assets/v2-tools/personas-tool-list.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/personas-tool-list.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=17c169b8ab73dec57632438090e5ceb7 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/personas-tool-list.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=72c3bb1de3ce537712ef8ab06dde6ed6 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/personas-tool-list.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=0bc7eee9a3e033812720d2531834fd5c 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/personas-tool-list.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=cbeedb7d3c2f0e7edc14fbd7c74cf40d 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/personas-tool-list.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=d51c711a8a98bf878b60348c7f219b90 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/personas-tool-list.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=cc93d199b42db045581e9c0c20222343 2500w" />

### Tool Prompts

The tool's **prompt** tells the agent when to use it. Be specific:

**Good prompt:**

```
Use this tool when the caller wants to schedule a demo call
and has confirmed they're available next week.
Don't use for general questions about the product.
```

**Bad prompt:**

```
Schedule meetings
```

### Parameter Modes in Personas

Every tool field needs a value. Where does that value come from? That's what parameter modes solve.

**Agent Mode** - The field is for the AI agent to fill in based on the call conversation.

During the call, the agent listens to what the caller says and extracts the value when the tool is used. This is for information the caller provides that you couldn't know ahead of time.

*Use Agent Mode when:*

* The caller provides their name, email, or phone number
* The caller mentions their preferences or requirements
* The caller describes a problem or request
* Any information that comes from what the caller says

*Don't use Agent Mode when:*

* You already know the value (use Manual Mode instead)
* The system already has the value (use Linked Mode instead)

Example: The caller says "my email is [john@example.com](mailto:john@example.com)" - the agent captures "[john@example.com](mailto:john@example.com)" from the conversation and uses it in the tool.

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=f9378d42e770347743767e0c5fdc0fb3" alt="Agent Mode in Personas" data-og-width="2056" width="2056" data-og-height="1001" height="1001" data-path="tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=a0c6a1980db3f81e1872f0eff4189865 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=6632550a31f265fd298534cc9e0f02a7 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=51b1f85c966cf256748a695aafcc40c1 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=1b418a19ea544081c84cf324cee12efa 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=057901268af90cf6972b8470abf826d8 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/agent_mode_slack_example.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=c0cf1cfd93cc950ffeb80f91d84c04c6 2500w" />

**Manual Mode** - You know the value ahead of time. It never changes.

Use this for fixed values that are the same for every call.

Example: Always book on the "Sales Demos" calendar. Always set the lead source to "phone\_call".

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/static_input_mode.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=f6ab4b808a63e8c5d1ee5f41fafcf391" alt="Manual Mode in Personas" data-og-width="1968" width="1968" data-og-height="684" height="684" data-path="tutorials/tutorials-assets/v2-tools/static_input_mode.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/static_input_mode.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=71a80097059a5691617b96745a9a0476 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/static_input_mode.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=30c21ec2a8b343c7402be27df594cf3e 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/static_input_mode.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=e35a29bbdad2c4ab75d78e16277b1863 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/static_input_mode.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=5d13a831eb28c27d8d9b3fec84bdce25 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/static_input_mode.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=a379d02dc77e8ea1a8d6902510d75e5f 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/static_input_mode.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=3b39c6f2a4d5c6b5d949ba4aba3060be 2500w" />

**Linked Mode** - The system already knows this value. No need to ask or configure.

Use this for system variables that are automatically available.

Example: `{{from}}` is the caller's phone number - we already have it. `{{call_id}}` is the unique identifier for this call.

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=3098e497c0a4d790778032cb63a810a0" alt="Linked Mode in Personas" data-og-width="2056" width="2056" data-og-height="828" height="828" data-path="tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=f1c57ac5c5d4cbec5b684bcaa92230d9 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=29a3b570b8740c8ef244878646656914 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=448b8c06ea495b7c7c55d6ff92c762d5 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=9aa6fe0ed9b1948d3684539e3ab2c123 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=42458962066d952c814255d6dcf3d5c9 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/linked_mode_SMS_example_link_phonenumber.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=bd28db2063d6677b1a0f34ef0ba952f0 2500w" />

**Important:** In Pathways, Agent Mode works differently. You add tools using the **Custom Tool node**, and the agent doesn't fill these fields automatically. Instead, you use Variable Extraction in earlier nodes and link to those variables in the Custom Tool node's Fields section. See the Tools with Pathways section below.

***

## Tools with Pathways

In Pathways, you control when tools run and how parameters are filled. The agent doesn't fill fields automatically - you link them to pathway variables.

### How It Works

1. Extract variables in earlier nodes using Variable Extraction (caller name, email, etc.)
2. Add a Custom Tool node to your pathway
3. In the Fields section, select which pathway variables to use for each tool input
4. The tool runs when the pathway reaches that node

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_modal.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=727b218d9411207f14414e4591ce0991" alt="Custom Tool Modal" data-og-width="1339" width="1339" data-og-height="2244" height="2244" data-path="tutorials/tutorials-assets/v2-tools/custom_tool_modal.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_modal.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=32a3674e7b7fc032f6df3026f7ee68cb 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_modal.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=a9f931c07bfeaecb24e5028ab2a5430a 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_modal.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=c11cb0590bb19fad450b7a880a52caad 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_modal.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=2945c702407ec6f51ea5a867c962b72b 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_modal.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=8c3c0f2874848cf7f1893ada469b2fe6 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_modal.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=c718be4d34b02b938d0f0f21433cb917 2500w" />

### Parameter Mapping in Pathways

In Pathways, the tool doesn't run on its own - you control exactly when it fires and what data it uses.

**Manual Mode** - Same as Personas. Fixed value you set in advance.

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=d7ae064a324dd66de0800ca2192fe401" alt="Parameter Mapping in Pathways" data-og-width="1256" width="1256" data-og-height="404" height="404" data-path="tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=45368ef39d8a556e4be18e1ca46d4827 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=f9bd5215859c969f8768aa15c77dbca1 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=a65952b6096fbe9bb31a78e691f6e731 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=ad6c4ff48b01e59a09ae2ac0d53cfd41 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=5dacb5bc740bdc38e4b08ae7ca1eb94f 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_parameter_mapping.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=7c3fdb43d8c0311cff2b8b38e4c698cd 2500w" />

**Agent Mode fields** - Here's the key difference: the agent doesn't fill these automatically during the call. Instead, you extract variables earlier in your pathway and link them in the Custom Tool node's Fields section.
Example: You extracted `customer_email` in a previous node. Now you select it for the email field.

**Linked Mode** - System variables like the caller's phone number and call ID are available automatically.

### Example

1. Earlier node extracts `customer_email` and `customer_name` using Variable Extraction
2. Custom Tool node Fields section:
   * email → select `customer_email`
   * name → select `customer_name`
3. Tool executes with those values

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=d97701ffab8121d78ef3c409d92714a2" alt="Pathway Example with Tool" data-og-width="5088" width="5088" data-og-height="3548" height="3548" data-path="tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=d3869314833650059d92cdff86d204a5 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=a61572293472653d1439aa73d2315130 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=2299c5bc345572d8ee9ea7c3e2586c3a 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=41de96db4c5a5d43ccabc093234058d3 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=fbe39247da62ee402c44753cb83968a4 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/custom_tool_pathway_example_with_slack.jpeg?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=bcfb438d61ed662cf23843ad67f9ee45 2500w" />

### Response Routing

Route your pathway based on tool results:

| If   | Condition      | Then Go To        |
| ---- | -------------- | ----------------- |
| `ok` | equals `true`  | Confirmation Node |
| `ok` | equals `false` | Error Handler     |

Available conditions: `==`, `!=`, `>`, `<`, `contains`, `is null`, `is not null`

***

## Response Variables

When a tool runs, it returns data you can use in your conversation or pass to other tools.

**Why response variables exist:** After booking a meeting, you might want to tell the caller the confirmation number. After creating a contact, you might want to confirm their record was saved. Response variables let you capture this data and use it.

### Response Modes

**Capture Response** - The tool waits for a response and captures the data. Use this when you need to check if the request succeeded, get data back (like a confirmation number), or route your pathway based on the result.

**Fire and Forget** - The tool sends the request but doesn't wait for a response. Use this when you don't need confirmation, speed is critical, or the action is fire-and-forget (like logging or notifications).

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/response_modes.jpeg?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=48e89a05b1618cfc7eb13563ac2a9208" alt="Response Modes" data-og-width="5088" width="5088" data-og-height="3548" height="3548" data-path="tutorials/tutorials-assets/v2-tools/response_modes.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/response_modes.jpeg?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=17fe64c5567a7c8845f34b7a401d00cd 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/response_modes.jpeg?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=0316c5998cf709318e17c5b834fbff0f 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/response_modes.jpeg?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=2ea33c0f357076c98a9645974465e82d 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/response_modes.jpeg?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=57cae922367e68173bf30e13ffb40df0 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/response_modes.jpeg?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=eba23a6c0afac279ad1531a68874cbc8 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/response_modes.jpeg?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=e83500c5bd191e345aba68befcde91d7 2500w" />

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=441d277fc7e495826c5b23f559a69df6" alt="Response Variables" data-og-width="1256" width="1256" data-og-height="372" height="372" data-path="tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=3c6b8fe1a93a12008e6b32e1a500f95c 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=d3249b1664d3eb7aee19c9acb01fe0f7 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=248244c4611b109583f3fe06a306ee0c 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=f525c84f0b8e43b1b0cc1f0dd4d85e52 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=7cfa4e9bf067a0031c5ff21e49272d3a 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/pathway_tool_response_variables.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=80055749809bb21f82d249ff5d9c9558 2500w" />

### What you get back (Capture Response)

* Whether the tool succeeded or failed
* A status message
* The actual data from the service (contact ID, booking URL, etc.)

**How to use them:**

* In the Tool Builder, you define which fields to capture
* Use `{{variable_name}}` syntax to reference captured data
* Route your pathway based on success or failure

***

## Monitoring

Tools give you full visibility into what's happening with your tools.

**Analytics Panel** - In the Tools Hub, the Analytics tab shows execution logs, error rates, and performance metrics across all your tools.

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=be8344e21722a715b96e74c24a040d85" alt="Analytics Panel" data-og-width="3170" width="3170" data-og-height="3294" height="3294" data-path="tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=1f5facb8ff928bd74f0ff2c53fcba9ba 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=a7947ce46fe43da8e12897ea369d48ab 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=7c2d7f5d39dafefd5c109e1886ea0c95 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=12be7fc934e5c9fe62390a594f7aba44 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=60c8d08c36092d551937ef5556494a48 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_analytics_pannel.png?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=cc7fd79ab1e5bca03f3791bd4ae5bafe 2500w" />

**Tool Logs in Call View** - When reviewing a specific call, see exactly what happened with each tool - what was sent, what came back, and the result.

<img src="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg?fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=66505ea59aea301ac7db54274bd0dd99" alt="Tool Logs in Call View" data-og-width="1085" width="1085" data-og-height="1308" height="1308" data-path="tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg?w=280&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=adf53bd9b4adbfccc0510089d7818393 280w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg?w=560&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=b2d3903a5c7b67978290730b275a7e39 560w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg?w=840&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=036eb369373099c14ecfb17b5c1a34f2 840w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg?w=1100&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=5dbccb4671f5ddddcada15641f392c19 1100w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg?w=1650&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=9e88a722c29231b9080f2fadd098d8c4 1650w, https://mintcdn.com/blandai/NBG7NZ-bEQFyvhvo/tutorials/tutorials-assets/v2-tools/tool_logs_in_call_view.jpg?w=2500&fit=max&auto=format&n=NBG7NZ-bEQFyvhvo&q=85&s=94992e10f3036830665e95ce03d19bd9 2500w" />
