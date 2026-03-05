> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Twilio Studio Flow Integration

> Integrate Bland within Twilio Studio Flows

## Overview

Enterprise customers can integrate Bland within their existing Twilio Studio Flows, allowing seamless transitioning in and out of existing telephony infrastructure.

Pre-requisites:

* Your own Twilio account
* An Existing Twilio Studio Flow hooked up to a Twilio phone number
* A Bland Pathway

## Step 1: Bland Twilio Setup

1. Create an `encrypted_key` on the same Twilio account that your Studio Flow is hooked up to using the "BYOT" page in the [Dev Portal](https://app.bland.ai/dashboard/add-ons).
2. Import the phone-number(s) that the Studio Flow is hooked up to through.

## Step 2: Twilio Studio Flow Setup

1. Add a "twiml-redirect" widget to the flow where you want to transition to Bland.
2. Name this widget EXACTLY "bland\_widget".
3. Change the url field to the following: `https://us.api.bland.ai/incoming?encrypted_key=YOUR_ENCRYPTED_KEY&param=YOUR_PARAM`

* You MUST add the encrypted key associated with step 2. Any additional parameters will be populated as variables in the Bland Pathway.

This will transition the call to Bland from a studio flow. To transition out of Bland, you'll need to add a "Twilio Studio Flow" node within the Bland Pathway.

## Step 3: Transitioning out of Bland back to Studio Flow (optional)

1. Add a "Twilio Studio Flow" node where you'd like to transition out of Bland.
2. Follow the instructons in the studio flow node to complete the full setup.
