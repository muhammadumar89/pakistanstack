---
title: Read the hoist before the shift: AI for mine safety in Pakistan
seo_title: AI for Mine Safety in Pakistan
subtitle: A lift cable wears out slowly. An AI the mine owns can read the wear before the next shift goes down.
date: 2026-12-05
institution: Mining
problem: A hoist cable's loads, run hours and inspections sit in separate records, so no one sees it wearing out
source_url: https://www.thenews.pk/print/1452263-another-shangla-miner-killed-in-darra-adamkhel
corroboration_url: https://www.nation.com.pk/04-Dec-2026/miner-killed-two-injured-coal-mine-accident
architecture_url: https://codeatoms.ai/remote-mine-satellite-pakistan/
ontology_url: /ontology/mining/
video_url: https://www.linkedin.com/feed/update/urn:li:activity:7534653995852800000/
cover_photo: /assets/blog/mine-hoist-safety-pakistan.jpg
cover_alt: A road winding through the dry rocky hills of Kohat in Khyber Pakhtunkhwa, Pakistan, the district where the coal mines of Darra Adam Khel sit
cover_credit: Photo: Mir Abdullah Shah, Kohat · Pexels
description: A lift cable snapped in a Darra Adam Khel coal mine on 2 December. An AI a mine owns reads every hoist's load, hours and inspections each shift.
---
> On Dec 2, a lift cable snapped in a coal mine in Darra Adam Khel.
> A miner from Shangla was killed. Two others were seriously hurt.

> By late October, 83 Shangla miners had died in mine accidents this year.

> The lift hauls coal up from deep underground, shift after shift.
> A cable wears out slowly, under heavy loads and long hours.

> Loads, hours and inspections sit in separate records.
> No one reads them together.

> This is work AI can do.

> It reads every hoist's load, hours and inspections, every shift.
> It flags a cable that is wearing out before the next shift starts.

> A named mine manager approves every action it suggests.
> The mine's records stay inside the company, inside Pakistan.

> An AI you own learns from every shift. A rented one learns for its vendor.

> Pakistan Stack aims to save $2 billion in automated decision making.

Those are the lines of [our film on this problem](https://www.linkedin.com/feed/update/urn:li:activity:7534653995852800000/).
What follows is the problem, how it runs today, and the design that solves it.

## The problem

On Wednesday 2 December 2026, the cable of a lift broke in a coal mine in Darra Adam Khel, in Khyber Pakhtunkhwa.
The lift carries coal from deep underground to the surface.

One miner from Shangla district was killed and two others were seriously injured, as [The News](https://www.thenews.pk/print/1452263-another-shangla-miner-killed-in-darra-adamkhel) and [The Nation](https://www.nation.com.pk/04-Dec-2026/miner-killed-two-injured-coal-mine-accident) reported on 4 December.
Both report that the cable snapped suddenly while the men were at work.

It is one accident in a long run.
[The Northern Post](https://urdu.thenorthernpost.net/%d8%af%d8%b1%db%81-%d8%a2%d8%af%d9%85-%d8%ae%db%8c%d9%84-%da%a9%d9%88%d8%a6%d9%84%db%81-%da%a9%d8%a7%d9%86-%d8%b4%d8%a7%d9%86%da%af%d9%84%db%81-%da%a9%d8%a7%d9%86-%da%a9%d9%86/) counted 83 miners from Shangla killed in mine accidents this year by 24 October.

Both newspapers report that around 66 per cent of Shangla's people depend on mining for a living.
So the safety of a hoist in one mine reaches families across a whole district.

## How it runs today

A hoist cable does not fail in a day.
It wears under every load it lifts and every hour it runs.

The evidence of that wear exists, in pieces.
The tonnage lifted is in the production record, the run hours are in the shift record, and the last inspection is in a register.

Each record is kept for its own purpose.
No one reads the three together, shift by shift, for each cable.

So a cable near the end of its life looks the same as a new one until someone inspects it.
The same is true of the checks a provincial inspectorate of mines makes, which see a mine on the day of the visit.

## What the AI does

It keeps one record for every hoist and every cable.
Each shift it adds the loads lifted, the hours run and any inspection finding.

From that record it works out how much of the cable's working life is used.
It flags the cables that are close to their limit, and the ones whose inspection is overdue, before the next shift starts.

The flag names the hoist, the reason and the evidence behind it.
The manager sees a short ranked list, with the cable most in need of attention at the top.

It makes no claim about any one accident.
It makes sure the wear that the mine's own records already show is read, every shift, by someone who can act.

## How it is deployed

Each mine runs its own system over its own records.
It reads the production, shift and inspection records the mine already keeps and changes none of them.

Agents draft and people decide, by name.
The mine manager approves taking a hoist out of service, the engineer approves each inspection and cable change, and the shift supervisor confirms the loads and hours.

Every approval is recorded with the role, the time and a written reason.
An inspectorate that runs the same system over the mines it oversees can send its inspectors to the hoists the evidence names.

Many mines sit far from a reliable connection.
So the system runs on site and keeps working when the link is down.

## Why the mine owns it

Those records hold how a mine produces and how its people work.
They stay inside the company and inside Pakistan.

An AI you rent learns for its vendor.
One you own learns for you, and every shift makes it sharper.

So the system runs inside the mine, air gapped where it needs to be, on open weight models and software it owns.

## The reference design

Our open design for mining in Pakistan is [Sovereign AI Reference Architectures for a Remote Mine on a Satellite Link](https://codeatoms.ai/remote-mine-satellite-pakistan/).
It covers a remote site that runs its own AI on site, with agents that draft and named people who approve.

The hoist record described here applies that pattern to one piece of equipment.
The object model it draws on is the [Pakistan Stack ontology for Mining](/ontology/mining/).

This piece is written from public news reports and that open design.

## The goal

This is one problem in one industry.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
