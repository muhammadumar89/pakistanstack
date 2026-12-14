---
title: Dig without striking gas: AI for excavation near high pressure gas lines in Karachi
seo_title: AI for Gas Pipeline Damage Prevention in Pakistan
subtitle: Twice in eight weeks, digging on one bus route in Karachi broke a high pressure gas line. An AI the gas company owns checks every dig against the lines beneath it, and the network engineer decides.
date: 2026-12-14
institution: Gas transmission and distribution (public reports)
problem: Excavation crews and the gas company share the same ground without a shared live view of where high pressure lines run, so a line is found when a bucket strikes it
source_url: https://arynews.tv/gas-supply-suspended-in-parts-of-karachi-after-brt-digging-damages-pipeline
corroboration_url: https://www.pakistantimes.com/karachi-brt-gas-pipeline-damage-askari-park-19141/
architecture_url: https://codeatoms.ai/dc-interference-gas-pipelines-pakistan/
cover_photo: /assets/blog/excavation-gas-line-strikes-pakistan.jpg
cover_alt: An aerial view straight down on Karachi, with a main road, a round park and dense streets where gas lines run beneath
cover_credit: Photo: Tahamie Farooqui, Karachi · Pexels
description: On 12 December digging in Karachi broke a 12 inch high pressure gas line near two hospitals. An AI the gas company owns checks every dig before it starts.
---
## The problem

On 12 December 2026, [ARY News](https://arynews.tv/gas-supply-suspended-in-parts-of-karachi-after-brt-digging-damages-pipeline) reported that excavation on a bus rapid transit route near Askari Park damaged a 12 inch high pressure gas line.
Supply stopped to areas around two major hospitals while crews repaired it.

[Pakistan Times](https://www.pakistantimes.com/karachi-brt-gas-pipeline-damage-askari-park-19141/) reported the same break the same day.
On 18 October, [Dawn](https://www.dawn.com/news/2037943/digging-for-red-line-damages-gas-pipeline-disrupts-supply) reported a high pressure line damaged by digging on the same project, on University Road.

Two strikes in eight weeks on one route.
Each one is a decision made at the edge of a trench: is it safe to dig here today?

## How it runs today

The gas company knows where its lines run.
The construction crew knows where it will dig tomorrow.

The two pictures meet on site, often when the ground is already open.
A strike is repaired in hours, and the next dig on the route starts the same way.

## What the AI does

The gas company writes its network down as an ontology: every line with its diameter, pressure and depth, every valve, and the rule for how close a dig may come.
Aineko, our coding agent, builds it with the company's own engineers.

Each planned dig is checked against the lines beneath it before it starts.
When a dig comes too close to a high pressure line, an agent drafts the response: mark the line, send a watcher, or isolate the section first, with the valves to close and the customers who would lose supply.

## How it is deployed

It runs on the gas company's own servers, on models it holds, inside Pakistan.
The network engineer on duty approves, changes or rejects every draft, and each decision is on the record with the engineer's reason.

[Corridor Guard](https://codeatoms.ai/dc-interference-gas-pipelines-pakistan/), a Pakistan reference design for gas pipeline corridors, shows the network layer this rests on.
The [ninety day trial plan](/trial-plan/) shows how one route goes from modelled to measured in thirteen weeks.

## Why the company owns it

The map of a city's high pressure gas network is a matter of public safety.
It stays on the company's own hardware, and what the system learns from every dig improves the company's own models.

## The value

Every dig near a high pressure line checked before the ground opens.
Supply to hospitals and homes kept on, instead of restored after a strike.

Our ambitious goal is to save $2 billion in automated decision making.
Every dig decided on the record before it starts is one step toward it.
