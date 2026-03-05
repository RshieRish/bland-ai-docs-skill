> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Secrets

> How to securely create, store, and reference secrets in workflows.

## Introduction

Secrets in Bland allow you to securely store and manage sensitive values such as API keys, access tokens, and other credentials. These secrets can be injected into your prompting without exposing them in plaintext.

To access the secret manager, go to:
[https://app.bland.ai/dashboard/secrets](https://app.bland.ai/dashboard/secrets)

<img src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/secrets_manager.jpeg?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1094204514125786367181cfed6b0104" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Secrets Manager" data-og-width="5088" width="5088" data-og-height="3364" height="3364" data-path="tutorials/tutorials-assets/secrets_manager.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/secrets_manager.jpeg?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=902f73b68005388a150b9a84c8cc690f 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/secrets_manager.jpeg?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=031cf089250b48ac8e177da0759a3556 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/secrets_manager.jpeg?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=4078fe4159ff9be272a38d660dc1bdd3 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/secrets_manager.jpeg?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=d7d749099f7001a3b88cc43d4b8b4ada 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/secrets_manager.jpeg?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=5f7f0a48ec22ae6c71cd23137021fea0 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/secrets_manager.jpeg?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=944fa1d8ad5df31d0d363b1cd2d7925f 2500w" />

***

## Accessing the Secret Manager

Secrets are located under the **Tools** section in the dashboard. The main view, **Secret Manager**, displays all secrets associated with your account, showing:

* The secret **name**
* The **reference variable format** ([see how to reference secrets](/tutorials/secrets#referencing-secrets))
* The **secret type** (Static or Refresh)

***

## Secret Types

Bland supports two types of secrets:

### Static Secrets

Static secrets are manually entered and do not change unless updated by a user. These are ideal for persistent values like API keys.

**Fields required:**

* Secret name (used to reference the value)
* Secret value (stored encrypted)

### Refreshable Secrets

Refreshable secrets are dynamically fetched from an external service at a defined interval.

**Fields required:**

* Name
* Webhook URL
* HTTP request type (GET or POST)
* Headers (optional)
* Body (if using POST)
* Refresh interval (in minutes; max: 1440 minutes or 24 hours)
* JSON path for extracting the secret value from the response

> **Important Note**: For refreshable secrets, all parameters must be URL encoded and included directly in the webhook URL. Parameters cannot be sent in the request body or through content-type headers, as these options are not supported currently.

<img src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/refresh_secret.jpeg?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=daed41e5e0b06a6eb7f136c562f5b3da" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Secrets Manager" data-og-width="5088" width="5088" data-og-height="3364" height="3364" data-path="tutorials/tutorials-assets/refresh_secret.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/refresh_secret.jpeg?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c451235d019a8661943de2507af37117 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/refresh_secret.jpeg?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=db643747acccf3ef28199b6debd5ff6f 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/refresh_secret.jpeg?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=97d912cab5ee5cd4bba1024dfc91fee2 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/refresh_secret.jpeg?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c3adb2ddea627e7883b9bd58be79c952 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/refresh_secret.jpeg?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=78bee6189d2af95a69caf6a73025bf1f 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/refresh_secret.jpeg?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=227bb12776b05d8c35310be4cd2e748b 2500w" />

***

## Referencing Secrets

Secrets can be referenced in workflows using double curly braces. You can use this variable in your webhook authorization and request headers.

```bash  theme={null}
{{ SECRET.SECRET_NAME }}
```

<img src="https://mintcdn.com/blandai/ZRFYO0M5cy6D5c0T/tutorials/tutorials-assets/webhook_with_secret.jpeg?fit=max&auto=format&n=ZRFYO0M5cy6D5c0T&q=85&s=db26877d5ed9846a335f418da312178f" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Secrets Manager" data-og-width="5088" width="5088" data-og-height="3364" height="3364" data-path="tutorials/tutorials-assets/webhook_with_secret.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/ZRFYO0M5cy6D5c0T/tutorials/tutorials-assets/webhook_with_secret.jpeg?w=280&fit=max&auto=format&n=ZRFYO0M5cy6D5c0T&q=85&s=b53a683bcf79c403545657934cd4b490 280w, https://mintcdn.com/blandai/ZRFYO0M5cy6D5c0T/tutorials/tutorials-assets/webhook_with_secret.jpeg?w=560&fit=max&auto=format&n=ZRFYO0M5cy6D5c0T&q=85&s=86dfc8e3648c819c40bf39581e5d8a2d 560w, https://mintcdn.com/blandai/ZRFYO0M5cy6D5c0T/tutorials/tutorials-assets/webhook_with_secret.jpeg?w=840&fit=max&auto=format&n=ZRFYO0M5cy6D5c0T&q=85&s=bee046a9f503dd2932de30d26295653a 840w, https://mintcdn.com/blandai/ZRFYO0M5cy6D5c0T/tutorials/tutorials-assets/webhook_with_secret.jpeg?w=1100&fit=max&auto=format&n=ZRFYO0M5cy6D5c0T&q=85&s=8c2b15905edd64cc8882b4da41aa88d7 1100w, https://mintcdn.com/blandai/ZRFYO0M5cy6D5c0T/tutorials/tutorials-assets/webhook_with_secret.jpeg?w=1650&fit=max&auto=format&n=ZRFYO0M5cy6D5c0T&q=85&s=bcafdc3a565e6a15a7e7b97dab8d95f2 1650w, https://mintcdn.com/blandai/ZRFYO0M5cy6D5c0T/tutorials/tutorials-assets/webhook_with_secret.jpeg?w=2500&fit=max&auto=format&n=ZRFYO0M5cy6D5c0T&q=85&s=f480cc1beb02f1ffcb37523d9590148b 2500w" />

Additionally, you can use your secrets in your custom tools.

<img src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/tools_secret.jpeg?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=585de12949d5fca49c81862735f6513e" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Secrets Manager" data-og-width="5088" width="5088" data-og-height="3364" height="3364" data-path="tutorials/tutorials-assets/tools_secret.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/tools_secret.jpeg?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a34155fe5d360a7f392093e8f6a046a2 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/tools_secret.jpeg?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=e6996b1deedf284179ca693239d07f79 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/tools_secret.jpeg?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=499557c7b5477c607087d21d385f3189 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/tools_secret.jpeg?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=75c9c36c3cc30954b877393cef38029c 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/tools_secret.jpeg?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a0df1bc093be6f6a678b4662e278ec07 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/tools_secret.jpeg?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=39cd0a14d9e15e8aec1aeade6d2fc923 2500w" />

***

## Managing Secrets

* **Edit**: You can update the names of secrets, however secrets cannot be viewed or edited after creation.
* **Delete**: Removes the secret permanently.

***

## Best Practices

* Use lowercase, underscore-separated names (e.g., `slack_token`)
* Never expose secrets directly in plaintext inputs
* Use refreshable secrets for short-lived tokens
* Rotate static secrets regularly
