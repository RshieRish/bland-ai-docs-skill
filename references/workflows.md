# Bland AI Task Routing

Use this file to jump from a user request to the smallest set of relevant docs.

## Core calling flows

- Outbound call dispatch: `references/docs/api-v1/post/calls.md`
- Simple task-based outbound call: `references/docs/api-v1/post/calls-simple.md`
- Pathway-based outbound call: `references/docs/api-v1/post/calls-simple-pathway.md`
- Call details and transcript retrieval:
  - `references/docs/api-v1/get/calls-id.md`
  - `references/docs/api-v1/get/calls-corrected-transcript.md`
  - `references/docs/api-v1/get/calls-id-recording.md`
- Stop active calls:
  - `references/docs/api-v1/post/calls-id-stop.md`
  - `references/docs/api-v1/post/calls-active-stop.md`

## Inbound numbers and telephony

- List/configure inbound numbers:
  - `references/docs/api-v1/get/inbound.md`
  - `references/docs/api-v1/get/inbound-number.md`
  - `references/docs/api-v1/post/inbound-number-update.md`
- Buy/upload/delete numbers:
  - `references/docs/api-v1/post/inbound-purchase.md`
  - `references/docs/api-v1/post/inbound-insert.md`
  - `references/docs/api-v1/post/inbound-number-delete.md`
- BYOT setup guide: `references/docs/tutorials/custom-twilio.md`

## Pathways, personas, and memory

- Pathways tutorial and concepts: `references/docs/tutorials/pathways.md`
- Pathway CRUD/versioning:
  - `references/docs/api-v1/post/pathways.md`
  - `references/docs/api-v1/post/update_pathways.md`
  - `references/docs/api-v1/get/pathway.md`
  - `references/docs/api-v1/get/pathway_versions.md`
- Personas tutorial and APIs:
  - `references/docs/tutorials/personas.md`
  - `references/docs/api-v1/post/personas.md`
  - `references/docs/api-v1/patch/personas-id.md`
- Memory setup and APIs:
  - `references/docs/tutorials/memories.md`
  - `references/docs/api-v1/post/memory-create.md`
  - `references/docs/api-v1/get/memory-context.md`
  - `references/docs/api-v1/patch/memory-contact-id-summary.md`

## Tools, webhooks, and integrations

- Webhook node usage in pathways: `references/docs/tutorials/webhooks.md`
- Tooling guide:
  - `references/docs/tutorials/v2-tools.md`
  - `references/docs/tutorials/v2-tools-built-in.md`
  - `references/docs/tutorials/v2-tools-custom-api.md`
- Tool APIs:
  - `references/docs/api-v1/post/tools.md`
  - `references/docs/api-v1/post/tools-tool-id.md`
  - `references/docs/api-v1/get/tools.md`

## Knowledge base and citations

- Knowledge base ingestion:
  - `references/docs/api-v1/post/knowledge-learn-file.md`
  - `references/docs/api-v1/post/knowledge-learn-web.md`
  - `references/docs/api-v1/post/vectors.md`
- Knowledge query and management:
  - `references/docs/api-v1/post/knowledge-chat.md`
  - `references/docs/api-v1/get/vectors-id.md`
  - `references/docs/api-v1/patch/vectors-id.md`
- Citation schemas:
  - `references/docs/enterprise-features/citations.md`
  - `references/docs/api-v1/post/citation-schemas.md`
  - `references/docs/api-v1/post/citation-schemas-backfill.md`

## SMS and web widget

- SMS tutorial: `references/docs/tutorials/sms.md`
- SMS APIs:
  - `references/docs/api-v1/post/sms-send.md`
  - `references/docs/api-v1/post/sms-create.md`
  - `references/docs/api-v1/get/sms-conversations.md`
- Chat/web widget:
  - `references/docs/tutorials/chat-widget.md`
  - `references/docs/api-v1/post/widget.md`
  - `references/docs/api-v1/get/widgets.md`

## Enterprise setup

- SSO: `references/docs/enterprise-features/SSO.md`
- SIP integration: `references/docs/enterprise-features/SIP-integration.md`
- JWT signing/auth: `references/docs/enterprise-features/jwt-authentication.md`
- Infrastructure and releases: `references/docs/enterprise-features/infrastructure-and-releases.md`

## Release and migration checks

- Product and API changes: `references/docs/changelog/`
- Billing/plan behavior: `references/docs/platform/billing.md`

## Search patterns

- Find exact endpoint file:
  - `rg "api-v1/post/calls" references/index.md`
- Find field name across docs:
  - `rg "persona_id|pathway_id|encrypted_key" references/docs`
- Find enterprise auth docs:
  - `rg "SSO|OIDC|SAML|JWT|SIP" references/docs/enterprise-features`
