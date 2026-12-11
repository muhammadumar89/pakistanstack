---
title: Check every instruction: AI for power plant cyber defense in Pakistan
seo_title: AI for Power Plant Cyber Defense in Pakistan
subtitle: Pakistan's National CERT warned on 9 December that a forged email can read and send mail as staff with no password. A power plant that owns its AI checks every instruction against what the machines are doing, so the forgery stands out.
date: 2026-12-11
institution: Power generation
problem: Turbine readings, work orders and emails sit in separate systems, so a forged instruction cannot be told from a real one until the machines show it
source_url: https://www.dawn.com/news/2050232/n-cert-warns-of-microsoft-exchange-spoofing-flaw
corroboration_url: https://itinsider.pk/national-cert-exchange-advisory/
architecture_url: https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/
cover_photo: /assets/blog/power-plant-cyber-defense-pakistan.jpg
cover_alt: The reservoir at Tarbela Dam, Pakistan, with the dam embankment and hills behind it
cover_credit: Photo: SalmanSaqib, Tarbela Dam · Pexels
description: On 9 December Pakistan's National CERT warned of an email flaw being exploited. A power plant that owns its AI checks every instruction against its machines.
---
> Is your power plant safe from cyber attacks?

> On Dec 9, Pakistan's National CERT issued an urgent warning: hackers are exploiting a flaw in office email servers.

> With one crafted email, they can read and send mail as a member of staff, with no password at all.

> In November, it warned that attackers now use AI and agentic tools to strike faster and at greater scale.

> It named power generation among the targets, and said a changed plant setting can be the sign of an attack.

> At a power plant, an email that looks like it came from the manager can ask a shift to change a setting.

> Today the turbine readings, the work orders and the emails each sit in a different system.

> So no one can tell a real instruction from a forged one until the machines show it.

> This is work AI can do.

> It brings every turbine, sensor, work order and person onto one ontology the plant owns, in OaC, Ontology as Code.

> Every instruction is checked against what the machines are actually doing and who may give it. What does not match stands out.

> Its memory keeps every attempt, so the next one is caught faster. A named shift engineer approves every action.

> It reads the control system one way and never writes to it. That map of every weak point stays inside Pakistan.

> AI attacks at machine speed. A power plant needs AI of its own to defend at the same speed.

> Pakistan Stack is transforming Pakistan's state owned enterprises with AI, to save $2 billion in automated decision making.

Those are the lines of our film on this problem.
What follows is the problem, how it runs today, and the design that solves it.

## The problem

On 9 December 2026, [Dawn](https://www.dawn.com/news/2050232/n-cert-warns-of-microsoft-exchange-spoofing-flaw) reported an urgent advisory from the National Cyber Emergency Response Team to government institutions and public and private organisations.
A flaw in a widely used office email server is being exploited, and one crafted email lets an attacker read and send messages on a member of staff's behalf, with no password.

[ITInsider](https://itinsider.pk/national-cert-exchange-advisory/) reported the same advisory, numbered NCA 29 and dated 8 December, and its call to apply the emergency mitigation on priority.
On 5 November, in an advisory [Dawn reported](https://www.dawn.com/news/2042639), the same team warned of AI, bots and agentic tools used to automate attacks.

That November advisory named power generation and distribution among the essential services at risk.
It said changes to power generation parameters, or unexpected changes to pressure, temperature or cooling settings, could indicate an attack.

## How it runs today

A plant holds its truth in separate places.
The control system holds what the turbines are doing, the maintenance system holds the work orders, and email holds the instructions people send each other.

An instruction to change a setting arrives as a message.
The shift checks it against its own judgement, under time pressure, with no single view of whether it matches the plant's state or comes from someone who may give it.

So a forged instruction looks like a real one.
The first sign can be the machines themselves.

## What the AI does

It keeps one model of the plant.
Every turbine, sensor, setting, work order, role and approval is a linked object in it.

When an instruction to change a setting arrives, it is checked against three things.
What the machines are doing now, whether an open work order calls for it, and whether the sender's role may give it.

What does not match stands out, with the records behind it shown beside the flag.
Its memory keeps every attempt, so the next one like it is caught faster.

## How it is deployed

The system runs inside the plant, on hardware the plant controls.
It reads the control system through a one way link and never writes to it.

Agents flag and draft, and people decide, by name.
A named shift engineer approves every change before it reaches the machines.

Every decision is recorded with the role, the time and a written reason.
The rules are written as OaC, Ontology as Code, that the plant's own engineers can read, test and change.

## Why the plant owns it

The map of every weak point in a power plant is the most sensitive record it holds.
It stays inside the plant and inside Pakistan.

When a better open weight model ships, the plant swaps it in and keeps the ontology, the rules and every attempt it has learned from.
That is what [sovereign AI for Pakistan](/sovereign-ai/) means in practice, and the same design runs [air gapped inside a plant](/air-gapped-ai-pakistan/).

## The reference design

Our open design for this problem is [Steam Turbine Condition Monitoring](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/).
It was drawn for a power plant in Pakistan, reading the control system one way on the plant's own hardware.

This piece is written from public news reports and that open design.

## The goal

This is one problem in one kind of institution.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
