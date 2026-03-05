> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Batch Calls

> Send out a batch of calls to a csv of recipients.

## Introduction

Batch calls let you initiate high-volume call campaigns by uploading a list of recipients via CSV. These calls share a dynamic prompt or pathway, and you can monitor progress and results from a centralized dashboard.

Common use cases include:

<CardGroup cols={2}>
  <Card title="Outbound Campaigns" icon="megaphone">
    Reach customers with limited-time offers or updates.
  </Card>

  <Card title="Customer Reminders" icon="bell">
    Follow up with clients for appointments, payments, or check-ins.
  </Card>

  <Card title="Lead Qualification" icon="headset">
    Qualify or re-engage leads from your CRM or sign-up funnel.
  </Card>

  <Card title="Data Collection" icon="database">
    Prompt users for updated contact info, preferences, or survey responses.
  </Card>
</CardGroup>

***

## Creating a Batch Call

To start a batch call:

1. Navigate to the [Batch Calls](https://app.bland.ai/dashboard/batches) page in the sidebar.
2. Click **Create Batch Call** in the top right.

You'll land on a configuration screen similar to the normal call creation flow, with the addition of a **CSV upload step**.

Batch calls are built around a CSV file containing all information on your recipients, with each row representing a single recipient.

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_create.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=8fa3db43c1135873a391c721c8425fbe" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Batch Call Creation UI" data-og-width="5088" width="5088" data-og-height="3342" height="3342" data-path="tutorials/tutorials-assets/batch_call_create.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_create.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=4d35828366d171aeaed0d29da4e2ab16 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_create.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=2e725f05fa8a1691538d96ad3a203eab 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_create.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=e21329d382f398470a37eeb6f827e71f 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_create.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=748406ed6ee0b9281a5dc7479fe49c8c 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_create.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=3265de84bb0940f858f0d44b8df3f2c9 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_create.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=6498655fb7e0ebf6bba0a4cf359cf0a2 2500w" />

### Required Fields

Your uploaded CSV must include at least one column titled `phone_number`.

Additional columns can be included to define dynamic variables referenced during the call.

> **Important**: Column names cannot contain spaces since they are used as variables in pathways. Use underscores or camelCase instead (e.g., `customer_name` or `customerName`, not `customer name`).

Example format:

| phone\_number | business\_name   | previous\_customer | champion\_name | webhook                                                      |
| ------------- | ---------------- | ------------------ | -------------- | ------------------------------------------------------------ |
| +12345678909  | South Bay Coffee | Yes                | Sarah H        | [https://example.com/webhook1](https://example.com/webhook1) |
| +10987654321  | John's Laundry   | No                 | John W         | [https://example.com/webhook2](https://example.com/webhook2) |

With this CSV, we are aiming to send 2 calls out in our batch, to +12345678909 and +10987654321.

In each of those calls, we can have access to the information in the other columns (business\_name, previous\_customer, champion\_name, webhook) throughout our prompt or pathway, similar to request data in a normal call.

In order to gain access to these, we can either format the CSV column names to prepend 'request\_data.' to each column name (request\_data.business\_name, request\_data.previous\_customer, etc.) or we can convert them all through our UI:

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_csv_conversion.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=c4f0b31cfbf96d91c7312dcd9931dc8c" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Batch Call CSV Conversion" data-og-width="5088" width="5088" data-og-height="4660" height="4660" data-path="tutorials/tutorials-assets/batch_call_csv_conversion.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_csv_conversion.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ab0c1f29829c7598708bc4eeed5ec47a 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_csv_conversion.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=c11c295ea896c125a09ada6b6f92157d 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_csv_conversion.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=62e3f5722e616e66c98e1559d03bc975 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_csv_conversion.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=481f52910058d25a021008fa274a9c8d 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_csv_conversion.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=5307b737245c63cf9b11f3e834abc280 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/batch_call_csv_conversion.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=fa171637e72c3e32d91ff65f7024b757 2500w" />

> Above shows how we set each column to be mapped to use as request data during each call. Alternatively, you can set each column to be mapped to any other call configuration setting.

Once we mark the column as request data, we can reference it in our prompt or pathway using the familiar `{{column_name}}` syntax.

***

## Monitoring Batch Progress

You can monitor batch progress in two ways: **polling** the batch and logs endpoints, or **receiving status webhooks** when using the API.

### Status webhook (API)

When creating a batch via the API, you can pass an optional **`status_webhook`** URL. We will send HTTP POST requests to that URL at each major lifecycle step and when the batch finishes, so you get push updates without polling.

**When we call it:** We POST once per phase: `validating` → `dispatching` → `in_progress` (or `in_progress_chunked` for large batches) → optionally `waiting_for_scheduled_calls` → then one final event: `completed`, `failed`, or `completed_partial`. Each request is JSON with `batch_id`, `status`, and `timestamp`; final events include call counts or error `code` and `reason` when applicable.

**Best practice:** Your endpoint should respond with **200 within a few seconds**. Do any heavy processing asynchronously so the batch workflow is not delayed (we wait up to 10 seconds per webhook call).

See the [Create Batch API reference](/api-v1/post/batches#status-webhook) for the full payload shape and example bodies.

### Dashboard and polling

After launching a batch, return to the [Batch Calls](https://app.bland.ai/dashboard/batches) dashboard

You'll see each batch listed with:

* **Status** (e.g. Completed, Partial, Failed)
* **Batch Name**
* **Batch Timestamp**
* **Batch ID**
* Buttons to **View Logs** and **Cancel** the Batch

### Understanding Batch Statuses

Your batch will progress through various statuses as it processes. Here's what each status means:

<AccordionGroup>
  <Accordion title="Active Statuses (In Progress)">
    * **Initializing** - The batch is being set up and prepared for processing. This happens immediately after creation.
    * **Validating** - The system is verifying your CSV format, phone numbers, and call parameters before dispatching.
    * **Dispatching** - Calls are being actively sent out to recipients from your CSV.
    * **In Progress** - Calls are actively being processed and conversations are ongoing.
    * **In Progress (Chunked)** - Large batches are being processed in smaller chunks for better performance.
    * **Waiting for Scheduled Calls** - The batch is waiting for calls with specific start times to be executed.
  </Accordion>

  <Accordion title="Final Statuses (Completed)">
    * **Completed** - All calls in the batch were successfully processed and finished.
    * **Completed Partial** - Some calls succeeded, but some failed or were skipped. Check the logs for details.
    * **Failed** - The entire batch failed to process due to a critical error. Review the error logs for troubleshooting.
  </Accordion>
</AccordionGroup>

***

## Example Use Case

Let's say you're running a follow-up campaign for returning customers

Upload a CSV like:

| phone\_number | customer\_name | service       | date    |
| ------------- | -------------- | ------------- | ------- |
| 12345678909   | Emily          | Home Cleaning | July 10 |

Then set your prompt:

```mdx  theme={null}
Hi {{customer_name}}, just checking in to see if you'd like to 
schedule your next {{service}}. We're available as early as {{date}}. 
Would you like me to get that on the books?
```

The agent will automatically personalize each call using the values from that row in your CSV

***

## Frequently Asked Questions

<AccordionGroup>
  <Accordion title="What happens if a number is invalid?">
    Invalid or blank numbers will be skipped automatically and reported in the error logs
  </Accordion>

  <Accordion title="Can I use tools or pathways with batch calls?">
    Yes. Any tools or pathways configured in your call settings will apply across the batch
  </Accordion>

  <Accordion title="How do I access individual results?">
    Use the Call Logs page (filtered by batch ID) to inspect each call's transcript, outcome, and variables
  </Accordion>

  <Accordion title="How do I send a batch via API?">
    You can use our API to send a batch call. See our [API Reference](/api-v1/post/batches) for more details.
  </Accordion>
</AccordionGroup>
