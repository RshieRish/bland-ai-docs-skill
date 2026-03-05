> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Custom Code Node

> Execute custom JavaScript code within conversational pathways

## Overview

The Custom Code Node lets you run JavaScript within your conversations for advanced data processing, calculations, API calls, and business logic—all securely on Bland’s infrastructure, with fast performance and no need for outside services.

**Prerequisites:**

* A Bland Enterprise account with Custom Code Node access (reach out to Bland support to get access)
* A Bland Pathway configured for your use case
* Basic knowledge of JavaScript programming
* Understanding of JSON data structures

## Overall Call Flow

The custom code node follows this execution flow:

1. Agent enters the custom code node during pathway execution
2. Variables from the conversation are extracted and made available to your code
3. Your custom JavaScript code executes with access to these variables
4. The code processes the data and returns a JSON response
5. Returned data becomes available as variables in subsequent pathway nodes
6. Agent continues to the next node in the pathway

## The Custom Code Node

### Node Configuration

When you add a Custom Code Node to your pathway, you'll see a comprehensive interface for configuring your code execution:

<img src="https://mintcdn.com/blandai/J1ftAy4aMsUUPhgH/changelog_assets/05_12_2025/custom_code.png?fit=max&auto=format&n=J1ftAy4aMsUUPhgH&q=85&s=538cd6b4f43d5ce607feb51775f1f21f" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Custom Code Node Configuration" data-og-width="5088" width="5088" data-og-height="3190" height="3190" data-path="changelog_assets/05_12_2025/custom_code.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/J1ftAy4aMsUUPhgH/changelog_assets/05_12_2025/custom_code.png?w=280&fit=max&auto=format&n=J1ftAy4aMsUUPhgH&q=85&s=ff89949e050d50f291e238911e6fd5af 280w, https://mintcdn.com/blandai/J1ftAy4aMsUUPhgH/changelog_assets/05_12_2025/custom_code.png?w=560&fit=max&auto=format&n=J1ftAy4aMsUUPhgH&q=85&s=c948a2cbb2fa448b0f919f10135cd56c 560w, https://mintcdn.com/blandai/J1ftAy4aMsUUPhgH/changelog_assets/05_12_2025/custom_code.png?w=840&fit=max&auto=format&n=J1ftAy4aMsUUPhgH&q=85&s=d81e24d07cd4970b1fbcb464f2ec8679 840w, https://mintcdn.com/blandai/J1ftAy4aMsUUPhgH/changelog_assets/05_12_2025/custom_code.png?w=1100&fit=max&auto=format&n=J1ftAy4aMsUUPhgH&q=85&s=a243219cbed187c57239c8246d4c57a2 1100w, https://mintcdn.com/blandai/J1ftAy4aMsUUPhgH/changelog_assets/05_12_2025/custom_code.png?w=1650&fit=max&auto=format&n=J1ftAy4aMsUUPhgH&q=85&s=240b5db800cd55797f034a85d3417ac4 1650w, https://mintcdn.com/blandai/J1ftAy4aMsUUPhgH/changelog_assets/05_12_2025/custom_code.png?w=2500&fit=max&auto=format&n=J1ftAy4aMsUUPhgH&q=85&s=2f7605139beaabc2ec050769d7108804 2500w" />

### Reference Variables

The first section allows you to define variables to be used wihtin your custom code execution. These variables can be of two types:

* **Static Variables**: Constants that are definied in this section, and will be the same throughout all your calls.
* **Dynamic Variables**: Variables that are defined based on variables extracted previously in the pathway.

Below is an example of both:

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=4affb572461bd2d68271c7033c139c75" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Custom Code Node Variables" data-og-width="5088" width="5088" data-og-height="3952" height="3952" data-path="enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=7610fef8dd15475720eaae8a2436d22c 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=0f4af7e4d27f36055ad0fa5acae603ed 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ae6449b423373434ad78531e5e3cc7a9 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=d2a066e4b4ed80f3cbd5c95d35969198 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ff5848feb7b4342dcf9c037f5239af11 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/enterprise-features/enterprise-features-assets/custom_code_reference_variables.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ea1447434116baa985e83077dfb9eb7a 2500w" />

<Accordion title="Example">
  ```javascript  theme={null}
  export default {
      async fetch(request, env, ctx) {
          const json = await request.json();

          const age = json["user_age"]
          const county = json["county"]
          
          if (age > 25){
              return Response.json({
                  "qualified": true,
                  "county": county
              })
          } else {
              return Response.json({
                  "qualified": false,
                  "county": county
              })
          }
      }
  }
  ```
</Accordion>

Using dynamic variables allows you to build flexible custom code nodes that adapt to each user’s unique information.

> For instance, in the example shown, any caller under 25 will have their request automatically rejected.

To easily generate extraction code for your pathway variables, you can click the "Generate variable extraction code" button, and it will automatically insert into the editor.

In the example above, the following will be inserted:

```javascript  theme={null}
const age = json["user_age"]
const county = json["county"]
```

### Code Editor

The main code editor provides:

* **Syntax highlighting** for JavaScript
* **Auto-completion** and IntelliSense
* **Error detection** and debugging support
* **Code formatting** and indentation

### Test Mode

The Custom Code Node includes a robust testing environment:

**Test Mode Toggle**: Switch between normal editing and test mode

* **Normal Mode**: Configure actual variables that will be extracted from conversations
* **Test Mode**: Set mock values for testing your code logic
  **Mock Test Variables**: In test mode, you can provide sample data to test your code:
  **Run Test Button**: Execute your code with the mock data to see returned variables immediately

### Response Handling

The response from your custom code becomes available as variables in subsequent pathway nodes. Your code must return a JSON response using `Response.json()`.
Example response:

```javascript  theme={null}
return Response.json({
  processed_total: calculatedAmount,
  discount_applied: discountPercentage,
  final_price: finalAmount,
  customer_tier: tierLevel
});
```

These returned values (`processed_total`, `discount_applied`, `final_price`, `customer_tier`) become available as variables you can reference in later nodes using `{{processed_total}}`, `{{discount_applied}}`, etc.

For additional questions or advanced use cases, please reach out to [hello@bland.ai](mailto:hello@bland.ai) or through our support channels.
