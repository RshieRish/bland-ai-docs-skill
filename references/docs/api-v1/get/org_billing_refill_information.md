> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Get Organization Billing Refill Information

> Retrieve the recharge amount for an organization's billing.

### Headers

<ParamField header="authorization" type="string" required>
  Your API key for authentication.
</ParamField>

### Path Parameters

<ParamField path="org_id" type="string" required>
  The unique identifier of the organization.
</ParamField>

### Response

<ResponseField name="data" type="number | null">
  The amount to which the balance will be recharged, or `null` if refilling is not enabled.
</ResponseField>

<ResponseField name="errors" type="null">
  Always `null` on success.
</ResponseField>

<ResponseExample>
  ```json Response   theme={null}
  {
    "data": 50.00,
    "errors": null
  }
  ```
</ResponseExample>
