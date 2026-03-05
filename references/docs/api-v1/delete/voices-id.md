> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Delete a Voice

> Delete an existing cloned voice.

### Headers

<ParamField header="authorization" type="string" required>
  Your API key for authentication.
</ParamField>

### Path Parameters

<ParamField path="id" type="string" required>
  The `id` of the voice to delete.
</ParamField>

### Response

<ResponseField name="voice_id" type="integer">
  The unique identifier of the deleted voice.
</ResponseField>

<ResponseExample>
  ```json  theme={null}
  {
    "voice_id": 12345
  }
  ```
</ResponseExample>
