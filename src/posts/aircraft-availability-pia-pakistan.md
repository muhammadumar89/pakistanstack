---
title: Bring the fleet back: AI for aircraft availability at PIA
seo_title: AI for Aircraft Availability in Pakistan
subtitle: Fourteen aircraft wait for engines and parts. An AI the airline owns ranks which one can fly first, and the head of engineering decides.
date: 2026-12-09
institution: National airline
problem: Grounded aircraft return to service one by one as engines and parts arrive, and no single view shows which aircraft can fly soonest
source_url: https://www.brecorder.com/news/40447489
corroboration_url: https://propakistani.pk/2026/11/05/pia-reveals-when-karachi-to-london-flights-will-start/
architecture_url: https://codeatoms.ai/engine-mro-shop-us/
cover_photo: /assets/blog/aircraft-availability-pia-pakistan.jpg
cover_alt: A wide body airliner parked at a jet bridge on the apron at Karachi airport on a clear day
cover_credit: Photo: Taha Elahi, Karachi · Pexels
description: On 5 November PIA told lawmakers 17 to 18 aircraft fly and 14 wait for engines. An AI the airline owns ranks which aircraft can return first.
---
## The problem

On 5 November 2026, [Business Recorder](https://www.brecorder.com/news/40447489) reported a PIA general manager's briefing to the National Assembly Standing Committee on Privatisation.
When the airline was privatised, 15 aircraft were flying and 16 were grounded.

Now 17 to 18 aircraft fly and 14 remain on the ground.
They will return, he said, as engines and other parts arrive from international suppliers.

[ProPakistani](https://propakistani.pk/2026/11/05/pia-reveals-when-karachi-to-london-flights-will-start/) carried the same figures the same day.
Every aircraft that returns is a route flown, a schedule kept and seats sold.

## How it runs today

A grounded aircraft waits on several things at once.
An engine, a part on order, a check that must be finished, a certificate that must be signed.

Each of those lives in its own place.
Engineering tracks the checks, stores track the parts, the engine shop tracks the engines and planning tracks the schedule.

So the question every morning is hard to answer quickly.
Of the aircraft on the ground, which one can fly first, and what single thing is holding it back?

## What the AI does

It keeps one model of the fleet.
Every aircraft, engine, part on order, open task and certificate is a linked object in it.

It reads them together and ranks the grounded aircraft by how close each one is to flying.
Beside each one it shows the one thing still missing, and the date that thing is due.

When a shipment slips, the ranking moves.
If one engine could return two aircraft to service in a different order, it says so, with the reason.

It makes no claim the engineers cannot check.
Every ranking shows the records behind it.

## How it is deployed

The system runs inside the airline.
It reads the engineering, stores and planning systems and changes none of them.

Agents draft and people decide, by name.
The head of engineering approves which aircraft gets the next engine, and every release to service is signed by the licensed engineer it always was.

Every decision is recorded with the role, the time and a written reason.
So the next shift inherits the reasoning, and the system learns which delays really mattered.

The rules are written as OaC, Ontology as Code.
The airline's engineers can read them, test them against past returns to service and change them without waiting for a vendor.

## Why the airline owns it

These records describe a national carrier's fleet, aircraft by aircraft.
They stay inside the airline and inside Pakistan.

An AI you rent learns for its vendor.
One you own learns for you, and every aircraft returned makes it sharper.

So the system runs on open weight models and software the airline owns, on its own hardware.
That is what [sovereign AI for Pakistan](/sovereign-ai/) means in practice.

## The reference design

CodeNinja Atoms has not yet published an airline design for Pakistan.
The nearest open design is the [Industrial AI Reference Architecture for an Engine MRO Shop Floor](https://codeatoms.ai/engine-mro-shop-us/): engines, tasks, parts and approvals as one governed model.

The availability system described here applies that pattern to an airline's grounded aircraft.
More airline problems are gathered on [AI for airlines in Pakistan](/aviation/).

This piece is written from public news reports and that open design; it describes a design, not a deployment.

## The goal

This is one problem in one institution.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
