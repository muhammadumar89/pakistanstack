---
title: Inspect the riskiest factory first: AI for labour inspection in Pakistan
seo_title: AI for Factory Safety Inspection in Pakistan
subtitle: Licences, inspections and past accidents sit in different places. An AI the labour department owns reads them together and sends an inspector to the riskiest unit first.
date: 2026-12-08
institution: Provincial labour inspection
problem: An inspector picks which factories to visit from memory, because licences, inspections, complaints and past accidents are never read together
source_url: https://www.dawn.com/news/2047957/one-worker-killed-seven-injured-in-okara-fireworks-factory-explosion
corroboration_url: https://english.news.cn/20261130/3089a26be12e4abd8137f49f901c2b7d/c.html
architecture_url: https://codeatoms.ai/sovereign-hse-pakistan/
ontology_url: /ontology/automotive-and-manufacturing/
cover_photo: /assets/blog/factory-safety-inspection-pakistan.jpg
cover_alt: Black and white aerial view of an industrial area beside fields and a highway at Kala Shah Kaku, Punjab, Pakistan
cover_credit: Photo: Altaf Shah, Kala Shah Kaku, Punjab · Pexels
description: On 30 November a fireworks factory exploded in Okara. An AI the labour department owns ranks every unit by risk so an inspector visits the riskiest first.
---
> On Nov 30, police in Okara reported an explosion at a fireworks factory on the Okara Faisalabad Road.

> One worker was killed and seven were hurt. One of the injured was 12 years old.

> Two rooms of the factory collapsed, and the deputy commissioner ordered an inquiry.

> Residents and Rescue 1122 pulled the injured out of the debris.

> Today, an inspector chooses which factories to visit from what they and their colleagues remember.

> Licences, past inspections, complaints and earlier accidents are held in different places, so no one sees the whole risk.

> This is work AI can do.

> It can read every licence, inspection and past accident together, and rank which units carry the most risk.

> A young inspector then walks in knowing what a ten year inspector would know.

> A named labour officer approves every inspection order and every action that follows.

> The rules for what counts as risk live in OaC, Ontology as Code, that the department owns and can test.

> The records stay inside the department and inside Pakistan. An AI you rent learns for its vendor. An AI you own learns for you.

> Pakistan Stack is transforming Pakistan's state owned enterprises and government institutions with AI, to save $2 billion in automated decision making.

Those are the lines of our film on this problem.
What follows is the problem, how it runs today, and the design that solves it.

## The problem

On 30 November 2026, [Dawn](https://www.dawn.com/news/2047957/one-worker-killed-seven-injured-in-okara-fireworks-factory-explosion) reported an explosion at a fireworks factory near Okara, Punjab.
One worker was killed and seven were injured, one of them 12 years old.

The blast set the factory on fire and two rooms collapsed.
Residents and Rescue 1122 pulled the injured from the debris, and the deputy commissioner ordered an inquiry.

[Xinhua](https://english.news.cn/20261130/3089a26be12e4abd8137f49f901c2b7d/c.html) carried the same account from the police the same day.
Two of the injured were in critical condition, and an inquiry is under way to find the cause.

The cause is for that inquiry to find.
The problem this piece takes up is a wider one: how a department with few inspectors and many factories decides where to go first.

## How it runs today

A province has far more registered factories than inspectors, and every factory leaves records.
A licence, a renewal, an inspection report, a complaint, an accident return.

Each record is filed for its own purpose, in its own place.
No one reads them together for one unit, let alone for every unit in a district.

So an inspector plans the week from memory.
A ten year inspector remembers which units cut corners; a new inspector has to learn it the hard way.

## What the AI does

It keeps one record for every factory.
Into it go the licence and its conditions, every inspection and what it found, every complaint and every past accident.

It reads them together, all the time, and ranks units by risk.
A lapsed licence, an unresolved finding, a complaint about stored material and a past fire on the same street all count.

The inspector sees a short ranked list for the district, with the reason for each place on it.
A young inspector walks in knowing what the riskiest units have in common, the way a ten year inspector would.

It makes no claim about any one factory.
Every ranking is a reason to look, and only a visit decides what is true.

## How it is deployed

The system runs inside the labour department.
It reads the licences, inspections and returns and changes none of them.

Agents draft and people decide, by name.
A named labour officer approves every inspection order and every action that follows a visit.

Every decision is recorded with the role, the time and a written reason.
So the next officer inherits the reasoning, and the system learns which findings mattered.

The rules for what counts as risk are written as OaC, Ontology as Code.
The department can read them, test them against past cases and change a weight without waiting for a vendor.

## Why the department owns it

These records describe every factory and every worker in the province.
They stay inside the department and inside Pakistan.

An AI you rent learns for its vendor.
One you own learns for you, and every inspection makes it sharper.

So the system runs inside the department, air gapped where it needs to be, on open weight models and software it owns.
That is what [sovereign AI for Pakistan](/sovereign-ai/) means in practice.

## The reference design

Our open design for safety intelligence is [Sovereign HSE Watch](https://codeatoms.ai/sovereign-hse-pakistan/).
It was drawn for oil and gas operations; the same pattern of one risk ontology, ranked visits and named approvers serves a provincial labour department.

The object model it draws on is the [Pakistan Stack ontology for Automotive and Manufacturing](/ontology/automotive-and-manufacturing/).
The same pattern serves every [government institution](/ai-for-government/) that has to decide where scarce people go first.

This piece is written from public news reports and that open design.

## The goal

This is one problem in one institution.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
