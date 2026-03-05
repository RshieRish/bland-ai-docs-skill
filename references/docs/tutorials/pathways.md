> ## Documentation Index
> Fetch the complete documentation index at: https://docs.bland.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Conversational Pathways

> Gain greater control over your AI agent and the conversational flow. [Create a Pathway Now!](https://app.bland.ai/dashboard?page=convo-pathways)

[Template Pathway Video Tutorial](https://www.loom.com/share/be9d6f1072ae4267abc0717e36e66078?sid=82a7843f-9e7c-457a-8f7b-4d8ca026e1ff)

## Introduction

Conversational pathways are our new way of prompting Bland that has led to major breakthroughs in realism.

<CardGroup cols={2}>
  <Card title="Greater dialogue control" icon="message">
    Give your agent instructions on how it should respond at specific points of the conversation. Choose between prompting or fixed sentences.
  </Card>

  <Card title="Webhooks" icon="calendar">
    Execute webhooks at any point during the conversation, and send speech during/after the webhook.
  </Card>

  <Card title="End call" icon="phone-slash">
    Control when your agent ends the call
  </Card>

  <Card title="Knowledge Base" icon="database">
    Connect your agent to a knowledge base, to answer any questions the user has.
  </Card>
</CardGroup>

# Terminologies

To understand how pathways work, let's first understand the terminologies.

## Nodes

These blocks you see here are called Nodes.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=7bf1b75167acb628cce256dd4bc39f7d" data-og-width="395" width="395" data-og-height="215" height="215" data-path="tutorials/tutorials-assets/node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=839e095f39497924fbb2db6649e9f44f 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=42f9dd1e962fae7c3f2085ba796e9b7e 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ada50e547e7491c3e54fce9633aa8426 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=2b794259858ba0a98c77bd93c388749c 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=31f855a33fe30b9bf515471adb4d1273 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=3c43290002107db0f845612dcf39256d 2500w" />

## Pathways

Each of these dotted lines is called a Pathway. Their start end end points are the `Purple Circles` on the top and bottom of the nodes.

In order to create a pathway from a node, you would click on the purple circle at the bottom of the node and drag your mouse to connect to the top purple circle another node.

Upon doing so, you will now have a new dotted line connecting the two nodes, with a 'New Pathway' button in the middle of the line.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/new_pathway.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=92361b3d6c29eab7f9306f09ceca798c" data-og-width="512" width="512" data-og-height="613" height="613" data-path="tutorials/tutorials-assets/new_pathway.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/new_pathway.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=9769907deb25c914a570ed29dbb8889e 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/new_pathway.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6f85b01b2176fc0be5e20c28d7698732 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/new_pathway.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=9cf9d88e4989da0b26535323b9c3fe58 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/new_pathway.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a2d05eb4231719290c57992deb442c0e 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/new_pathway.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=3044ba9310cf44de749188bc8ec36c81 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/new_pathway.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=996fc382bcf87c577f4e7a338debb4ca 2500w" />

In order to instruct the agent when to take this pathway, you would click on the Edit icon on the 'New Pathway' button, and input the conditions for when the agent should take this pathway. In the above example, the agent would take this pathway if the user is not available to talk, so I labelled the pathway as 'not a good time to talk'.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/final_pathway.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=40815d4e24748506d9e0cdeafbc68ca0" data-og-width="504" width="504" data-og-height="612" height="612" data-path="tutorials/tutorials-assets/final_pathway.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/final_pathway.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6775222862032d3c063750c15d3ac91b 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/final_pathway.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ba6f938640efac8f41078b2168cfe054 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/final_pathway.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=93c91d0a441a1333764e23679916515c 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/final_pathway.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1d4920466db992bb266369981e1ce6ad 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/final_pathway.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=75d403375f19960964a4b76588627a95 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/final_pathway.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=66a8423bf3a49209f383bb18cf9598c8 2500w" />

And there you have it! You have now created a pathway from one node to another, and instructed the agent when to take this pathway. You can connect as many nodes as you want in this manner, and create as many pathways as you want. In order to create a new Node, press the 'Add new Node' button at the top-left of the screen.

# How the Pathways Agent Works

The agent starts at the first node, and then moves to the next node based on the pathway that the agent decides to take. The agent will then execute the instructions in the node as dialogue, and then move on to the next node based on the pathway that the agent decides to take. This process will continue until the agent decides to end the call.

The agent will make decisions based on the labels you put in the pathways, when connecting one node to another, and the dialogue generated will be based on the instructions you set in the nodes.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_label.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1b43945047d2ad5d7a9d234fada1e265" data-og-width="1578" width="1578" data-og-height="1070" height="1070" data-path="tutorials/tutorials-assets/pathway_label.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_label.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=095cab1edfc2ebb67c109ac4c33c90e4 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_label.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=26117aa2379a223f398641963c13787a 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_label.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=072b5732ac30a636ebeb01cab5c65a16 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_label.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=38f8781d728aa0c82cb2beca370fc251 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_label.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=f7e485244c0bc1bc7d90423f2b4456a4 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/pathway_label.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=82b7cdb1c069aaaabb809392ba38ee15 2500w" />

For Example,

In this example, at the node named 'Ask for reservation info', the node asks for the user's reservation information. Based on the user's response, the agent will then move on to the next node based on the labels you put in the pathways. For the current node, it will check if the user has provided reservation information where the number of guests is either less than 8 or more than 8. If the user has provided reservation information where the number of guests is less than 8, the agent will move on to the node named 'Reservation booking'. If the user has provided reservation information where the number of guests is more than 8, the agent will move on to the node named 'Transfer Call'. The agent will then execute the instructions in the node as dialogue, and then move on to the next node based on the pathway that the agent decides to take. And the process repeats!

## Conditions

Conditions are a way to provide the agent with a condition that must be met in order for the agent to move on to the next node. If the condition is not met, the agent will stay on the same node and ensure the condition is met until the condition is fulfilled.

Using the same example above, I set the condition for the 'Ask for reservation info' node as follows - "You must get the date, time, and number of guests for this reservation". This means that the agent will stay on the 'Ask for reservation info' node until the user provides the date, time, and number of guests for the reservation. If the user says something else or deviates from the conversation, the agent will stay on the 'Ask for reservation info' node and prompt the user to provide the date, time, and number of guests for the reservation.

This helps you to ensure that the user provides the necessary information before moving on to the next node, and helps you to control the flow of the conversation.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/condition_eg.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=5ee281c66a6b81bd83a91dfed1cce348" data-og-width="2368" width="2368" data-og-height="1724" height="1724" data-path="tutorials/tutorials-assets/condition_eg.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/condition_eg.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=f29d4ed7f117f2daa4f8514e27ddb0df 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/condition_eg.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=2554f5f6cf622d7811c79684c8712e3c 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/condition_eg.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=86321df680c05f7417cff7f574c220d0 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/condition_eg.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=89eee5b7ea421f18a6c25c705565aba5 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/condition_eg.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=f997dc4a8bac43fc904ba6c7143d581d 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/condition_eg.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=779f002e3e2204cb3a1992dab1583af6 2500w" />

## Global Nodes

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=795b1434e3098bbd4e894493d155bb79" data-og-width="228" width="228" data-og-height="208" height="208" data-path="tutorials/tutorials-assets/global_node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b9ef6b8125c5f0aa7652d252d4eb47f2 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=4c91f2b47f7faa68dece86b4de93d353 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a8e3f57aff6a2e05469031280627e13a 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=0647b678e598d7180f12d1b4d99b91eb 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=cdb76813da2246f0c49e4405b52ba9a8 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=62b462b99e480fd8437adc6f2557e110 2500w" />

Global Nodes take precedence over the condition decisions made by the agent. You can treat a global node as a node, that every other node in the pathway has a pathway to, with the label as the 'Global Pathway Label'.

Using the Reservation Booking Example, if the user were to ask a question like 'What are the opening hours of the restaurant' when the agent is at the 'Ask for reservation info' node, the condition decision would not be met as the user did not provide the date, time, and number of guests for the reservation. However, the pathway label would be 'user has a question about the restaurant's hours or location', which links to a Global Node. As Global Nodes take precedence over the condition decision, the agent would then move to the 'Global Node' named 'Restaurant Questions' and provide the user with the opening hours of the restaurant. After providing the user with the opening hours of the restaurant, the agent would then automatically return to the 'Ask for reservation info' node, and continue with the flow of the conversation.

This helps you to handle edge cases where the user might ask a question that is not related to the current conversation, and allows you to provide the user with the information they need, before returning to the conversation.

Tip: The variables `{{lastUserMessage}}` and `{{prevNodePrompt}}` can be used in the Global Node to provide the agent with context on what the user said, and steering the conversation back to its own original goal.

<Accordion title="Example Global Node Prompt:">
  You are to answer any questions the user has, to the best of your knowledge. If you do not know the answer, simply say 'I don't have that information at that moment'. Do not make up any information/facts about the appointment.

  After you answer the question, you are to direct the conversation back to your initial goal, which was as follows:

  Previous Goal:
  `{{prevNodePrompt}}`

  If you deem the goal as achieved, you can simply ask the user 'So, shall we proceed?' . If the goal has not been achieved, you are to steer the conversation back to achieve your goal.
  If you deem the goal as achieved, simply confirm the result with the user. If the goal has not been achieved, you are to steer the conversation back to achieve your goal.

  ```
  Examples
  --
  assistant: what date works for you?
  user: what day is it today?
  assistant: The day today is April 15th. So, what date works for you?
  --

  -- 
  assistant: what date works for you?
  user: probably tomorrow, what time does the clinic open?
  assistant: The clinic opens at 9am. So, do you want to schedule for tomorrow?
  -- 
  ```
</Accordion>

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_eg.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=0b9077ef24528eea04c289017784d354" data-og-width="2378" width="2378" data-og-height="1752" height="1752" data-path="tutorials/tutorials-assets/global_eg.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_eg.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=0639b29956bab38593747a9f3f37e1c7 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_eg.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=f234939f1c3d23dcdba1cffd442dd009 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_eg.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=484e866fe872219ba151c25e8e310987 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_eg.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=ce28582c33c891f6ba08d04bf612eb3d 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_eg.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=e17d40ad55f71c1b33f411636db58d6f 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_eg.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=fcf4027a1da6657ea2f82b7e1bd931a2 2500w" />

# Node Types

There are currently 6 different types of Nodes

* Default
* Webhook
* Knowledge Base
* End Call
* Transfer Call
* Wait for Response

You can select the type of node you want by clicking on the dropdown of `Node Type`.

## Base/Default Node (Important!)

The default node provides the ability to generate a response to the user. This functionality is exposed to all other nodes as well.

You can either:

* Use the `Prompt` field to give instructions on what the agent should do at this point in the conversation. This is the recommended way to generate responses as it makes the conversation more human and natural.
* Enable the 'Static Text' toggle to provide a fixed response, and the agent will always say the same thing at this point in the conversation.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/default_node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=fb322e533aacfeb9d7aa2b9e520a02fd" data-og-width="1154" width="1154" data-og-height="561" height="561" data-path="tutorials/tutorials-assets/default_node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/default_node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=5c11167ff77ab5da3973a97cc401193e 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/default_node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=981ff24418fd71c0ecb688a9a4a10b8e 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/default_node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=0a49859e632827e40eb1810bb407dc88 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/default_node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a1c3a6dbecc8e2b0a02927faff6d610d 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/default_node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=4dbcd209e9ef1e4456378e04d5607f3c 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/default_node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=85b5867736fedfd838684631ff0f98ad 2500w" />

### Optional Decision Guide

The optional decision guide is only to be used if your phone agent currently is not going down the correct pathway. We do not expect this to happen often, but still want to provide you the tools to handle these issues if they arise.

It is a way to provide the phone agent with example scenarios of what the user might say, and what pathway the agent should take in response.

You would put in examples of what the user might say in the `User Input` field, and then in the `Pathway` field, you would provide the pathway the agent should take in response.

### Condition

The condition is a way to provide the agent with a condition that must be met in order for the agent to move on to the next node. If the condition is not met, the agent will stay on the same node and ensure the condition is met until the condition is fulfilled.

### Global Nodes

Each node can be configured to be a Global Node. Global Nodes are nodes that are accessible by every other node in the Conversational Pathway. This means that it has an implicit pathway to every other node, and the label would be the 'Global Label'.

After entering a Global Node, the agent will execute the instructions inside the Global Node, and then automatically return to the node it was at before entering the Global Node, so it can continue with the flow of the conversation.

In a Global Node, you can also forward the agent to another node, by toggling the 'Enable Forwarding', which will allow you to select the node you want to move the agent to. This is useful if you want to move the agent to a existing node for a certain scenario, which could happen at any point in the conversation.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=795b1434e3098bbd4e894493d155bb79" data-og-width="228" width="228" data-og-height="208" height="208" data-path="tutorials/tutorials-assets/global_node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b9ef6b8125c5f0aa7652d252d4eb47f2 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=4c91f2b47f7faa68dece86b4de93d353 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a8e3f57aff6a2e05469031280627e13a 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=0647b678e598d7180f12d1b4d99b91eb 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=cdb76813da2246f0c49e4405b52ba9a8 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/global_node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=62b462b99e480fd8437adc6f2557e110 2500w" />

## Transfer Call Node

The transfer call node is used to transfer the call to another number when the node is reached, and the dialogue at this node is complete.

As such, you may have the agent say any final words before the call is transferred.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/transfer_node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=43fb6cd994765ddd627047c25e335d79" data-og-width="963" width="963" data-og-height="598" height="598" data-path="tutorials/tutorials-assets/transfer_node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/transfer_node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=f2f8361c1ee328eb7fecdb81d7f55510 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/transfer_node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=770b9c635bdb836df36b9ea1c7951962 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/transfer_node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b3075afebf17f70c276a1eb6f373f1de 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/transfer_node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=8790716cf830b3da7cbf0a37f93c7f13 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/transfer_node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=a3c88fc02ee603861b5fe8e37f5626ea 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/transfer_node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=fd2a415e1752e85558f884a271492c56 2500w" />

## End Call Node

The end call node will end the call when the node is reached, and the dialogue at this node is complete.

As such, you may have the agent say any final words before the call is ended.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/end_node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=4087c580fce179c605789003d99ba76f" data-og-width="965" width="965" data-og-height="505" height="505" data-path="tutorials/tutorials-assets/end_node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/end_node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=8a17ddf908fed68cc61aa09681eb7a38 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/end_node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=fe212497980dc3a4d0db689ac4007107 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/end_node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1b1b3b4da8adda656fd7d4f1b5a52347 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/end_node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=275a484d85ffe442e07ccfef2458d025 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/end_node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=d9dd0604002a58c212b53319974ab062 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/end_node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=c86910834e9c3f2747fd4214fc6ef39d 2500w" />

## Knowledge Base Node

The knowledge base node is used to connect your agent to a knowledge base, to answer any questions the user has.

Paste in any text in the 'Knowledge Base' field, and the agent will search through the knowledge base to answer the user.

Coming soon - PDF Upload/Vector Database Integrations...

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/kb_node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=64e4655baa41accadd3a05b048e74c4f" data-og-width="973" width="973" data-og-height="675" height="675" data-path="tutorials/tutorials-assets/kb_node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/kb_node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=62c8281ccba314c182bd9d166c9cc21c 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/kb_node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=314d23c577df44a3b0298cee0e54e809 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/kb_node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=80d091f1c67a7fb5a8efeca209c1f506 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/kb_node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=27028107f1d4a8442598c760b8b17040 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/kb_node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=6d542fc54f461fe13fe69e6e3b64122e 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/kb_node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=b01f80bda8ca15764f77ca66a4c06263 2500w" />

## Wait for Response Node

The Wait for Response Node works the same way as the Default Node, except it is also equipped with the ability to wait if the user requires time to respond or needs to hold for a moment.

## Webhook Node

The webhook node is used to execute webhooks at any point during the conversation, and send speech during/after the webhook.

`Webhook Information` is all you need in order to execute a webhook, and works the same way as Dynamic Data. Refer to the [Dynamic Data](https://docs.bland.ai/tutorials/dynamic-data) section for more information...

Similar to how the dialogue is handled in all other nodes, you can control the dialogue sent before, and after the webhook is executed.

Variables received from the webhook can be used in the dialogue as well, as shown in the example below.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.png?fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=cbfbb34d41e4f7af079896c4d480f93d" data-og-width="963" width="963" data-og-height="896" height="896" data-path="tutorials/tutorials-assets/webhook_node.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.png?w=280&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=72e6402fdfd96ea0755e3415033e734c 280w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.png?w=560&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=639372e2fa1dfe8f230b6fe8632dd294 560w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.png?w=840&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=1a149f234030acbdb9945bea9adedc10 840w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.png?w=1100&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=446d137966a7ea5e3abc89bce2d85f93 1100w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.png?w=1650&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=504ef5ddfce2d18f98ecd17e3e423e65 1650w, https://mintcdn.com/blandai/yNGm7ZgdvbHHXay6/tutorials/tutorials-assets/webhook_node.png?w=2500&fit=max&auto=format&n=yNGm7ZgdvbHHXay6&q=85&s=52ce9ab9d54c25adbb854b6633335900 2500w" />

# Global Prompt for all Nodes

The 'Add Global Prompt to All Nodes' feature is to assist in providing context/instructions to the agent for all nodes, without having to manually input the same prompt for each node. One Example of a Global Prompt could be to provide the agent with instructions on how to handle the call, the tone of voice to use, or answering any questions the user might have.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/add_global_prompt.png?fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=935898e0dcaaf5bf4218059d3e63c021" data-og-width="2384" width="2384" data-og-height="718" height="718" data-path="tutorials/tutorials-assets/add_global_prompt.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/add_global_prompt.png?w=280&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=448eed3d354640de9fbe61b5e7e414b8 280w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/add_global_prompt.png?w=560&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=1d68d3520cbcfb99dbf75e4c958e1d05 560w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/add_global_prompt.png?w=840&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=5916a60c7a58adc777638d796ba60c3f 840w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/add_global_prompt.png?w=1100&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=01faef0656ee654fbc9f9251fd266e44 1100w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/add_global_prompt.png?w=1650&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=605be08339a8d57af4646fe4310bb487 1650w, https://mintcdn.com/blandai/i0CCF86_mmbZhfTa/tutorials/tutorials-assets/add_global_prompt.png?w=2500&fit=max&auto=format&n=i0CCF86_mmbZhfTa&q=85&s=ce687b154b139f383d36fe60c182c583 2500w" />

# Testing the Pathway Agent

Test your pathway agent by clicking **Test** in the pathway toolbar. There are three testing modes: web-based chat (text or voice), sending a real call to a phone number, and per-node unit testing.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-hero.png?fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=6455b9c080601a55db59fef9d782252d" data-og-width="2434" width="2434" data-og-height="1648" height="1648" data-path="tutorials/tutorials-assets/testing-hero.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-hero.png?w=280&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=d16d9a45a7fc01bb7767574266e52200 280w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-hero.png?w=560&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=486f0041fd4990b5270714e4cc734e16 560w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-hero.png?w=840&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=762dc641c645aeaba8e6f5d009c2a294 840w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-hero.png?w=1100&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=59e76e89c4d2c7da6d37f10ca546eee7 1100w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-hero.png?w=1650&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=46c178e795f6d6beaa7c10b88d6151f4 1650w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-hero.png?w=2500&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=2ef82fb4138212785e06e2403f622686 2500w" />

## Test Configuration

Each testing mode shares a common set of configuration options:

* **Load configuration** — Restore a previously saved test setup.
* **Start node** — Choose which node the conversation begins at. Defaults to the start node. Useful for testing nodes deeper in the pathway without replaying the full conversation.
* **Version** — Select which pathway version to test against (e.g., the current draft or a published version).
* **Request data** — Add key-value pairs representing context the agent should know (e.g., a caller's name or account ID). The agent sees both keys and values, and they're accessible via `{{variable_name}}` syntax in your prompts.
* **Use Candidate Model** — Test your pathway against a candidate model before promoting it.
* **Save configuration** — Save your current setup as a named configuration for reuse.

## Text Chat

The most common way to test. Type messages in the input field and the agent responds as it would on a live call. Each message displays a timestamp. As the conversation progresses, you can track which node the agent moves to next — when the route and loop condition steps resolve, the log shows the destination node for the following message.

## Voice Chat

Switch to the **Voice** tab to test your agent with speech. Voice-specific configuration includes:

* **Voice** — Select the voice the agent will use.
* **Language** — Choose the conversation language (e.g., English via Babel).
* **Block interruptions** — When enabled, prevents you from interrupting the agent while it's speaking.
* **Pronunciation Guide** — Add word-level pronunciation overrides for terms the agent may mispronounce (e.g., brand names, medical terms).

## Send Call

Click **Send call** to trigger a real phone call using your pathway configuration. The call behaves identically to a production call, and logs appear in the testing panel in real time.

## Branching

In any chat mode, you can branch a conversation from any user message to explore how the agent handles a different input at that point.

To create a branch, click the edit icon on a user message, change the text, and submit it. The agent generates new responses based on the updated message, and the conversation continues from that point forward. The original branch is preserved — you can swap between branches using the arrow controls that appear on the branched message (e.g., `1/2`).

This is useful for quickly testing how the agent responds to variations of a user message without restarting the conversation from the beginning.

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-branch.png?fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=32965e9bcc0237c7fbc5b3fead690e69" data-og-width="2159" width="2159" data-og-height="1091" height="1091" data-path="tutorials/tutorials-assets/testing-branch.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-branch.png?w=280&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=a7af03082c1a0da6feb6f1695ebd3056 280w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-branch.png?w=560&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=81628a37199cd4777c924c4c87c82ce6 560w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-branch.png?w=840&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=b3f132ab8a62212f8acca5183f64afcb 840w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-branch.png?w=1100&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=9ac42f05f4d279ff9a459f43c93e0d03 1100w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-branch.png?w=1650&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=fa467b8782b2bdba352969e9be1377c8 1650w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-branch.png?w=2500&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=b11b12f303e8e633b70bb0f62897911f 2500w" />

## Expanded Call Logs

Click **Expand all logs** to see detailed per-turn decision data for any test conversation. Each turn shows the following sections when relevant:

**Variable extraction** — Displays the extraction type and results. When variables are successfully extracted, their names and values appear (e.g., `party_size: 8`, `appointment_time: 9:30 AM`). The full list of available variables from previous nodes is also shown, along with the node each variable originated from.

**Loop condition** — Shows whether the loop condition was evaluated and its result. Includes the full loop condition prompt and a likelihood score (e.g., `Likely 7/10`). This is the only prompt shown directly in the expanded logs — node prompts and the global prompt are accessible from the node editor panel and the global prompt window respectively. When the condition is not yet met, the agent remains on the current node.

**Route** — Displays which outgoing pathway the agent chose and the other available options it could have taken.

**Interruption** — When a user interrupts the agent, the log shows the interruption event, including which node the agent returned to.

**Webhook** — For nodes that trigger webhooks, the log shows the URL, HTTP response status, response time, and the full response payload.

## Unit Testing

<img style={{ borderRadius: "0.5rem" }} src="https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-unit-tests.png?fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=cd9ffc79c64b767d39622041f6c11ef8" data-og-width="2074" width="2074" data-og-height="1230" height="1230" data-path="tutorials/tutorials-assets/testing-unit-tests.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-unit-tests.png?w=280&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=2576ef811db5881fcd9a780c47046887 280w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-unit-tests.png?w=560&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=f6a1e6348f60aefc7bfb537a62632cf5 560w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-unit-tests.png?w=840&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=b8ed5c479331613f93f84eb0e53a122e 840w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-unit-tests.png?w=1100&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=1a367fce276c712eb4ce247a48a98ef1 1100w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-unit-tests.png?w=1650&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=7743d48a5166b17660aaa14939083b11 1650w, https://mintcdn.com/blandai/DWkraIHAEj126onR/tutorials/tutorials-assets/testing-unit-tests.png?w=2500&fit=max&auto=format&n=DWkraIHAEj126onR&q=85&s=72c546695657858cb96875aec5486824 2500w" />

Unit testing lets you create reusable test cases for individual nodes using historical call data. This is useful for validating that prompt changes don't break existing behavior.

To set up a unit test:

1. **Select a node** — Choose the node you want to test from the dropdown.
2. **Select a Call ID** — Pick a historical call to use as conversation context.
3. **Select a user message** — Choose a specific user message from that call to replay against the node.
4. **Replacement message** *(optional)* — Override the original user message with custom text to test how the agent handles different inputs.
5. **LLM grading goal** *(optional)* — Describe what the agent's response should accomplish. This is used as the evaluation criteria for the test.

**Simulated variations** — Toggle this on to generate multiple variants (default: 5) of the user message with different communication styles. This stress-tests your prompt against a range of phrasings to ensure robustness.

Click **Run test** to execute. Results are evaluated using a **prompt-based** test — an LLM evaluates whether the agent's response satisfies the grading goal (or the node prompt if no custom goal is provided) and returns a Pass/Fail result along with a rationale.

When simulated variations are enabled, each variant shows its own response, extracted variables, and individual test results. You can expand any variant to see the full agent response and the grading rationale. A summary badge (e.g., `1/1 failed`) appears at the top of the test for quick pass/fail visibility.

***

# Variables

Reference variables in your pathway prompts using double curly braces: `{{variable_name}}`.

## Passing Variables into a Call

Pass variables into a call by including key-value pairs in the `request_data` field when sending a call. These become accessible in any node prompt using `{{variable_name}}` syntax.

## Built-in Variables

The following variables are available at every node without any configuration:

* `{{lastUserMessage}}` — The last response from the user.
* `{{prevNodePrompt}}` — The prompt from the previous node.
* `{{now_utc}}` — The current time in UTC.
* `{{from}}` — The phone number the call is from.
* `{{to}}` — The phone number the call is to.
* `{{call_id}}` — The unique identifier for the call.

## Extracting Variables from the Conversation

At each node, you can extract variables from the conversation so far using the **Extract Variables from Call Info** section. For each variable, specify:

* **Name** — The variable name you'll reference later (e.g., `party_size`).
* **Type** — `string`, `integer`, or `boolean`.
* **Description** — What information the variable should capture. The more specific this is — including expected formats and examples — the more accurately the agent will extract the value.

Extracted variables become available in subsequent nodes using the same `{{variable_name}}` syntax.

**Latency note:** Enabling variable extraction introduces slight latency, since the agent must extract variables from the conversation before generating dialogue for the next node.

**Webhook nodes:** Variable extraction runs *before* the webhook executes, so you can reference extracted variables in the webhook's request data. Variables returned in the webhook's `response_data` are also available in the dialogue generated after the webhook completes.

# Quick Start with Tutorial / Templates

To immediately start playing around with Conversational Pathways, you can use one of our templates. Visit the Conversational Pathways page on our Dev Portal, and duplicate the 'Restaurant Reservation' Template, and run through the agent to see how it works!
We have also created a video walkthrough of that template to help you get started!

[Video Walkthrough/Tutorial](https://www.loom.com/share/be9d6f1072ae4267abc0717e36e66078?sid=82a7843f-9e7c-457a-8f7b-4d8ca026e1ff)

Create a pathway now! Click [here](https://app.bland.ai/dashboard?page=convo-pathways) to get started!

If you have any additional questions, reach out on our [Discord](https://discord.gg/QvxDz8zcKe) and one of our engineers will help.
