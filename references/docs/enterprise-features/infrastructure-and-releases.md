> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Infrastructure & Releases

> Dedicated infrastructure, version-controlled releases, and canary deployments for enterprise customers.

## Dedicated Infrastructure

Every enterprise customer on Bland runs on **their own isolated infrastructure** — dedicated compute, dedicated containers, and dedicated resources. Your agents don't share capacity with anyone else.

This isn't a logical partition or a namespace. It's real, provisioned infrastructure — Kubernetes pods running exclusively for your organization, scaled to your traffic, and deployed independently of every other customer on the platform.

**What this means in practice:**

* **No noisy neighbors.** Your agent performance is never affected by another customer's traffic spike.
* **Independent deployments.** You upgrade on your own schedule, not ours.
* **Full isolation.** Your calls, your data, and your compute are separated at the infrastructure level.
* **Dedicated scaling.** Resources are allocated specifically for your workload — not shared from a pool.

***

## Agent Releases

When we ship a new version of the Bland agent runtime, it appears as a **named release** in your organization's Releases page. Each release includes a summary of what changed — new capabilities, bug fixes, performance improvements — so you know exactly what you're deploying.

<img src="https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/seranade_release.png?fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=1ea4b46b887cc1af3e986d3ce6fde2a2" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Agent Releases page showing the Serenade release with feature improvements" data-og-width="3024" width="3024" data-og-height="1720" height="1720" data-path="images/releases/seranade_release.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/seranade_release.png?w=280&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=f99a51a19cb387818eadc6c3eab23bdd 280w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/seranade_release.png?w=560&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=e2e6dec2ffbe3944e3d49b47cc2e451e 560w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/seranade_release.png?w=840&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=b80810cccd0f5a30e2f2ef3a09ee4b0e 840w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/seranade_release.png?w=1100&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=9bd6ef35458dc57a23b32821e694ec1b 1100w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/seranade_release.png?w=1650&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=cc3cea7da2894c839aac6c970d7d55b5 1650w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/seranade_release.png?w=2500&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=19b04cb2b742691bfcc824de281516d4 2500w" />

You choose when to adopt a new release. Your infrastructure stays on the version you've selected until you decide to move forward. No surprise upgrades, no unplanned changes to agent behavior mid-conversation.

<Info>
  Each release is pinned to a specific version of the agent runtime. Selecting a release deploys that exact version to your dedicated infrastructure.
</Info>

### Deploying a Release

When you select a new release, Bland performs a **zero-downtime rolling deployment** across your infrastructure. Your containers are updated one by one — at no point are calls dropped or interrupted. We wait until calls are completed before updating the container.

You can monitor the rollout in real time. The system tracks how many containers have been updated, how many are ready, and when the deployment is complete. If something goes wrong, the rollout stops automatically.

***

## Canary Deployments (Highly Recommended)

For teams that want an extra layer of confidence before going to production, Bland supports **canary deployments** — a way to run a new release on a separate set of containers alongside your production infrastructure and gradually route real traffic to it.

This is how you A/B test a new agent release against your live production version, with real calls, before committing to a full rollout.

<img src="https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_deployments.png?fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=58a1fc8ba720fe77e5f497efada7a79b" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Canary Deployments panel showing active canary with running containers" data-og-width="3016" width="3016" data-og-height="1720" height="1720" data-path="images/releases/canary_deployments.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_deployments.png?w=280&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=7e39490e2ae026872e98fedc64c8bdba 280w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_deployments.png?w=560&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=cfe8332feb4cdcd3744a1cf5fa245e4b 560w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_deployments.png?w=840&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=3df29b91af666063a8edabd7bea4ba44 840w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_deployments.png?w=1100&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=603acd12c72ea86ae9bebb5ff4e3467f 1100w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_deployments.png?w=1650&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=26f679d31f398f513e3d9748eaed3359 1650w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_deployments.png?w=2500&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=60d8c6fd8434073cf33bc79a0407ed7e 2500w" />

When you deploy a canary, Bland provisions a **completely separate set of containers** running the new release. These containers are fully isolated from your production infrastructure — they have their own compute, their own task queue, and their own scaling. Production continues running untouched. These containers are allocated exclusively to your canary deployment.

### How It Works

<Steps>
  <Step title="Deploy a canary">
    Select a release and deploy it as a canary. Bland spins up dedicated canary containers alongside your production infrastructure. No traffic is routed yet — you're just standing up the new release.
  </Step>

  <Step title="Sandbox and test out calls to your own number">
    Set up routing rules to route all calls to your number, to the canary deployment. This will help you validate that the new release is working as expected.
  </Step>

  <Step title="Configure traffic routing">
    Choose how much traffic to send to the canary. Start at 1% and scale up gradually, or use routing rules to target specific phone numbers, organizations, or agents.
  </Step>

  <Step title="Monitor and compare">
    Watch real calls flow through both versions. Track which calls are routed to canary vs. production, and compare performance side by side.
  </Step>

  <Step title="Promote or roll back">
    If the canary looks good, **promote** it — this deploys the canary version to your production infrastructure and tears down the canary containers. If something is not right, ping your Bland rep, and **tear down** the canary. Production was never touched.
  </Step>
</Steps>

***

## Traffic Routing

Canary routing gives you precise control over which calls hit the new version and which stay on production.

<img src="https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_routing.png?fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=d10df99bec6a3c57fd28aa75c2dc1c24" style={{ width: "100%", borderRadius: "0.5rem", marginTop: "1rem", marginBottom: "1rem" }} alt="Canary routing configuration with traffic rollout controls and routing rules" data-og-width="3018" width="3018" data-og-height="1722" height="1722" data-path="images/releases/canary_routing.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_routing.png?w=280&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=5daab00de06672f753b8702e2d059969 280w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_routing.png?w=560&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=2c9cf98081ad3f88992088b7852892bb 560w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_routing.png?w=840&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=3abc2254c1955bbe0d9e2d9988ecd52e 840w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_routing.png?w=1100&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=743d095bcfc9bf22760cfb7bdf0aa880 1100w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_routing.png?w=1650&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=f780bc62c0a9aaeaff55a7f699e108a2 1650w, https://mintcdn.com/blandai/a1e3LSrpIQFYXZPV/images/releases/canary_routing.png?w=2500&fit=max&auto=format&n=a1e3LSrpIQFYXZPV&q=85&s=0e30af33b392b1fa560a503c845145f5 2500w" />

### Percentage-Based Rollout

Use the traffic rollout slider to gradually shift traffic to the canary:

* **1%** — Smoke test with a handful of real calls
* **25%** — Validate at moderate scale
* **50%** — Split traffic evenly for a true A/B comparison
* **100%** — Full canary validation before promoting

### Rule-Based Routing

For more targeted testing, you can create **routing rules** that override the base percentage. Rules let you route specific traffic to the canary based on:

* **Phone number** — Route calls to or from specific numbers
* **Organization** — Send all traffic from a test org to the canary
* **Agent or pathway** — Isolate testing to a specific workflow

Rules are evaluated in priority order. The first matching rule determines where the call goes. If no rules match, the base traffic percentage applies.

<Info>
  **Example:** You're rolling out a new release that improves the scheduling node. You create a rule that sends 100% of calls from your QA organization to the canary, while production traffic stays on the current version. Once your QA team validates the behavior, you increase the base rollout to 10%, then 50%, and finally promote.
</Info>

### Call Logs

Every routing decision is logged. You can see exactly which calls went to canary vs. production, filter by time range or routing destination, and track the overall canary traffic percentage — giving you full auditability of what ran where.

***

## Why This Matters

Upgrading agent infrastructure in production is high-stakes. A regression in call handling, transcription accuracy, or response latency can directly impact your customers.

Canary deployments exist so you **never have to take that risk blind.**

* **Test with real traffic** before committing to a release
* **Catch regressions early** by comparing canary calls against your production baseline
* **Roll back instantly** — tearing down a canary takes seconds and production is never affected
* **Ship with confidence** knowing the new version has already handled live calls successfully

Combined with dedicated infrastructure and version-pinned releases, this gives your team complete control over what's running, when it changes, and how it's validated — without ever putting your live traffic at risk.
