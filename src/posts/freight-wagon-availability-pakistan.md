---
title: Put the waiting wagons back to work: AI for freight wagon availability in Pakistan
seo_title: AI for Freight Wagon Availability in Pakistan
subtitle: On 30 November the railways minister said 2,600 of the 4,500 freight wagons were in operation. An AI the railway holds drafts which wagon to repair next and where to send it, and the mechanical engineer decides.
date: 2026-12-17
institution: National railway freight (public reports)
problem: A freight fleet where many wagons wait for repair, with each wagon's history spread across workshop registers, so nobody can rank which repair puts the most capacity back on the line first
source_url: https://www.dawn.com/news/2047952
corroboration_url: https://tribune.com.pk/story/2643051/railways-eyes-rs160b-via-wagon-overhaul
architecture_url: https://codeatoms.ai/blog/industrial-data-ontology-freight-wagon-records-pakistan/
cover_photo: /assets/blog/freight-wagon-availability-pakistan.jpg
cover_alt: An empty railway platform with a steel footbridge, signals and tracks at Taxila under a bright sky
cover_credit: Photo: Shamshir Lall, Taxila · Pexels
description: Of 4,500 freight wagons, 2,600 were in operation on 30 November. An AI the railway holds ranks which repair returns the most capacity; an engineer decides.
---
## The problem

On 30 November 2026 the railways minister told [Dawn](https://www.dawn.com/news/2047952) that 2,600 of the railway's 4,500 freight wagons were in operation.
Officers were given three months to make the whole freight wagon fleet fit.

The same week, [The Express Tribune](https://tribune.com.pk/story/2643051/railways-eyes-rs160b-via-wagon-overhaul) reported a target to rehabilitate the high capacity wagons in phases by mid February 2027.
The aim it named was plain: more wagons available, more goods moved, more freight earned.

## How it runs today

A wagon's history lives in workshop registers, divisional examination books, stores ledgers and the builders' files.
Each workshop keeps it in its own words.

So the question that decides the next three months takes days to answer.
Which waiting wagons need one part and a day, which need a full overhaul, and which repair puts the most tonnes back on the line first.

## What the AI does

The railway writes its freight fleet down as an ontology: every wagon, batch, bogie, wheelset, brake, job card, part and workshop, as code in its own repository.
Aineko, our coding agent, builds it with the railway's own engineers.

Agents read the scanned register pages and draft each wagon's facts, with the page cited, for the records clerk to confirm.
Each week an agent drafts the repair queue for every workshop: the wagons that return to service soonest for the parts in store, and where each one is standing.

## How it is deployed

It runs on the railway's own servers, on open weight models it holds, inside Pakistan.
The divisional mechanical engineer approves, changes or rejects every queue, and each decision is on the record with the engineer's reason.

The [freight wagon records design](https://codeatoms.ai/blog/industrial-data-ontology-freight-wagon-records-pakistan/) shows how registers and builders' files become one governed model of the fleet.
The page on [AI for state owned enterprises](/ai-for-state-owned-enterprises/) sets out the approach, and the [ninety day trial plan](/trial-plan/build/) shows how one workshop goes from modelled to measured in thirteen weeks.

## Why the railway owns it

The record of a national freight fleet is national infrastructure.
It stays on the railway's own hardware, and what the system learns from every repair improves its own models.

## The value

Wagons back in service sooner, counted each week against the railway's own fleet register.
Every wagon returned is freight the railway carries and earns from.

Our ambitious goal is to save $2 billion in automated decision making.
Every repair queue drafted on the record is one step toward it.
