---
title: Berth the ship the yard can take: AI for berth and yard planning at Karachi Port
seo_title: AI for Port Berth Planning in Pakistan
subtitle: About fifteen ships waited off Karachi Port for a dry cargo berth in early December. An AI the port holds plans the berth and the yard together, and the duty berth planner decides.
date: 2026-12-15
institution: Port and shipping (public reports)
problem: Berths, yard space and the trucks at the gate are planned apart, so a ship can berth with nowhere to put its cargo while others wait off port
source_url: https://www.brecorder.com/news/40452668/congestion-at-ports-is-a-nightmare-haleem
corroboration_url: https://theazb.com/karachi-port-tariq-haleem-proposes-measures-to-reduce-business-costs/
architecture_url: https://codeatoms.ai/port-digital-twin/
cover_photo: /assets/blog/karachi-port-berth-waits-pakistan.jpg
cover_alt: Two blue ship to shore cranes over a container being loaded with baled cargo at Karachi Port on a clear day
cover_credit: Photo: Elements Interactive, Karachi · Pexels
description: About fifteen ships waited off Karachi Port for a dry cargo berth in December. An AI the port holds plans berth and yard together, a planner decides.
---
## The problem

On 9 December 2026, [Business Recorder](https://www.brecorder.com/news/40452668/congestion-at-ports-is-a-nightmare-haleem) reported that about fifteen ships were waiting off Karachi Port to berth at the dry cargo berths.
Most of them were costing an average of about $30,000 a day, the chairman of the FPCCI advisory council on ports said.

[The AZB](https://theazb.com/karachi-port-tariq-haleem-proposes-measures-to-reduce-business-costs/) reported the same figures.
It gave the cause on land: cargo storage inside the terminal is so short that trucks cannot gate in or out for days.

On 12 December two deepened berths, 17A and 17B, came into service, [Business Recorder reported](https://www.brecorder.com/news/40453288/karachi-port-operationalises-two-deepened-berths-for-larger-vessels).
Seven ships can now berth at once instead of five. More berths help only if the yard behind them can take the cargo.

## How it runs today

Which ship berths next is decided from the berth schedule.
How much the yard can hold, and how many trucks will clear it, sits in separate records with separate teams.

So a ship can berth and then wait alongside for space to land its cargo, while the next ship waits off port.
Every hour alongside without work is an hour another ship cannot use the berth.

## What the AI does

The port writes its operation down as an ontology: every berth, ship, cargo lot, yard block, gate lane and truck appointment, as code in its own repository.
Aineko, our coding agent, builds it with the port's own engineers.

Each shift, agents read the ships waiting, the yard space free and the trucks booked, and draft the berthing order that keeps the yard able to take each cargo.
Where the yard will fill first, an agent drafts the clearance that frees it, before the ship arrives.

## How it is deployed

It runs on the port's own servers, on models it holds, inside Pakistan.
The duty berth planner approves, changes or rejects every berthing order, and each decision is on the record with the planner's reason.

The [port digital twin design](https://codeatoms.ai/port-digital-twin/) shows how berths, yard and gate become one governed model.
The operation here is written for Karachi.
The [ninety day trial plan](/trial-plan/build/) shows how one terminal goes from modelled to measured in thirteen weeks.

## Why the port owns it

The berth and yard plan of a national port is commercially sensitive and a matter of national trade.
It stays on the port's own hardware, and what the system learns from every call improves the port's own models.

## The value

Hours alongside per call, measured against the port's own baseline.
New berths used for working ships, not waiting ones.

Our ambitious goal is to save $2 billion in automated decision making.
Every ship berthed on a decision the yard can keep is one step toward it.
