> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Blocked Numbers

> Understand how to manage and configure blocked phone numbers directly within the Bland dashboard.

## Overview

The **Blocked Numbers** feature allows you to prevent specific phone numbers from reaching your Bland inbound lines. You can manage these blocks through the main [**Phone Numbers** dashboard](https://app.bland.ai/dashboard/phone-numbers) in two ways:

* **Globally**: Block a number across all your inbound numbers
* **Individually**: Block a number for a specific inbound number only

***

## Global Number Block Rules

From the **Phone Numbers** page in the dashboard, you'll find the **Global Blocked Numbers** button in the top right corner.

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_global_numbers.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=4f730ea62be07bd696fa4ac428737be6" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Global Blocked Numbers" data-og-width="5088" width="5088" data-og-height="3744" height="3744" data-path="tutorials/tutorials-assets/blocked_global_numbers.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_global_numbers.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=e11f4abad69919bf99235fcfac98c2cb 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_global_numbers.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=1fe20d68988432f869f9033cdfadb1d7 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_global_numbers.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=b723904dc675fe4a52fec88b8599a7b7 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_global_numbers.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=5dc4e65b7a2a656da49387f753aa61e9 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_global_numbers.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=12d65f7ff3203f41aaa79df1ddd17bcc 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_global_numbers.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=69c85ff0672a3801eacf1c32fd39ec52 2500w" />

Clicking this button opens a list of phone numbers that are blocked across all your inbound lines. Any phone number added here will be rejected automatically, regardless of which inbound number they attempt to call.

***

## Individual Number Block Rules

You can also create block rules specific to a single inbound number.

1. Navigate to the **Phone Numbers** page
2. Click **Setup Call** on the desired number under the configuration column
3. Navigate to the **Blocked Numbers** tab at the top

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_specific_numbers.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=b6d271caef02736333e78f763d25b9db" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Blocked Numbers Tab for Individual Phone Number" data-og-width="5088" width="5088" data-og-height="3744" height="3744" data-path="tutorials/tutorials-assets/blocked_specific_numbers.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_specific_numbers.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=db992bbb8bda38bea28f0bac4866be3d 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_specific_numbers.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=e30235777c529cf078a67d589d185dcc 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_specific_numbers.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=b2449b92099e5f4df3e5a1e2dc89850c 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_specific_numbers.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=86ec421badadfdc4e2443ae5141f070a 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_specific_numbers.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=2b26eada1c77419c41f7242c8c7d04ce 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_specific_numbers.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=15349147b5bcfacdf1bd8033a3df43c8 2500w" />

Here, you can configure block rules that apply **only** to the selected number.

***

## Block Rule Fields

Each block rule in the table includes the following columns:

* **Blocked Number**: The E.164 formatted phone number that is blocked
* **Type**: `global` or `specific`, depending on whether it applies to all numbers or just one
* **Reason**: Optional text indicating why this number was blocked
* **Status**: Indicates if the rule is currently active; can be toggled without deleting
* **Created**: Date the rule was originally added
* **Actions**: Options to edit or delete the rule

***

## Adding Block Rules

When adding new block rules, you can paste or enter numbers in bulk using:

* Comma-separated values (CSV)
* Space-separated values
* New line-separated values

You may also optionally include a reason for blocking the number(s).

<img src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_number_add_modal.jpeg?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ba06ccdd81254423cc4310b0d9305ef2" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Add Block Rules Form" data-og-width="5088" width="5088" data-og-height="3744" height="3744" data-path="tutorials/tutorials-assets/blocked_number_add_modal.jpeg" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_number_add_modal.jpeg?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=bbeacaa2e9af243478603c9fd808ced5 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_number_add_modal.jpeg?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=b29bb6a0e276a0a5e5386195828bdff5 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_number_add_modal.jpeg?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=8373d35aa2a748c24c495f926c2f5a7a 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_number_add_modal.jpeg?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=81043a4f9aa98f1d380171c6f4016dd8 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_number_add_modal.jpeg?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=0cf801906e652a09e06553b565b7a099 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/blocked_number_add_modal.jpeg?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=0f8602e954c655ca17db460f7d37087f 2500w" />

***

## Editing Block Rules

Block rules can be edited after creation to:

* Update the **reason**
* Toggle **status** active or inactive

> Note: Once a block rule is created, the phone number itself becomes immutable. You cannot modify or replace it — only the reason and status can be changed.

***

## API Access

You can programmatically manage blocked numbers using our API.

[View the Blocked Numbers API Documentation](/api-v1/post/blocked-numbers)
