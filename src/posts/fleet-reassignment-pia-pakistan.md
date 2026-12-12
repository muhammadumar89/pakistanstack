---
title: Cover a lost aircraft overnight: AI for fleet reassignment at PIA
seo_title: AI for Airline Fleet Planning in Pakistan
subtitle: Two leased aircraft stopped flying without notice. An AI the airline owns shows, within minutes, which aircraft can cover which route, and the head of operations decides.
date: 2026-12-12
institution: National airline
problem: When a leased aircraft is withdrawn without notice, the airline must plan again which of its own aircraft fly which routes overnight, across crews, maintenance and permits
source_url: https://www.dawn.com/news/2047053
corroboration_url: https://www.arabnews.pk/pakistan/pakistan-airline-may-extend-saudi-aircraft-charter-deal-after-uk-flight-disruption-3008308
architecture_url: https://codeatoms.ai/passenger-rail-fleet-saudi-arabia/
cover_photo: /assets/blog/fleet-reassignment-pia-pakistan.jpg
cover_alt: An airliner being turned around on the apron at Karachi airport, with stairs, baggage loaders and a tug beside it
cover_credit: Photo: freestockpro, Karachi · Pexels
description: On 25 November PIA lost two leased aircraft without notice and moved its 777s to the UK overnight. An AI it owns shows which aircraft can cover which route.
---
## The problem

On 26 November 2026, [Dawn](https://www.dawn.com/news/2047053) reported that PIA's wet lease partner had suspended operations without warning.
Two flights were cancelled as passengers prepared to board, from London Heathrow and from Manchester.

PIA said it would fly its UK routes on its own Boeing 777s from the next day.
[Arab News](https://www.arabnews.pk/pakistan/pakistan-airline-may-extend-saudi-aircraft-charter-deal-after-uk-flight-disruption-3008308) reported on 28 November how the airline freed those aircraft.

It chartered three aircraft for fifteen days to fly its Jeddah and Madinah routes, under a temporary permission from the Civil Aviation Authority.
Its spokesperson gave the fleet as 31 aircraft: 12 Boeing 777s, 16 Airbus A320s and three ATRs.

## How it runs today

Losing two aircraft overnight is not one decision.
It is dozens, made at once, by people in different rooms.

Which 777 can take the London rotation without breaking its next check?
Which crews are qualified and rested, which routes give up an aircraft, and which permits are needed for a charter?

Each answer lives in its own system.
Maintenance planning, crew scheduling, network planning and the regulator's letters are read one by one, by phone and by spreadsheet, through the night.

## What the AI does

It keeps one model of the airline's operation.
Every aircraft, route, rotation, crew member, maintenance due date and permit is a linked object in it.

When an aircraft drops out, it shows the options within minutes.
Each option lists which aircraft moves, which route it leaves, which crews can fly it and what check or permit stands in the way.

It ranks the options by passengers protected and by the risk each one carries into the next week.
And it flags what a charter would need before anyone calls the regulator.

It makes no claim the planners cannot check.
Every option shows the records behind it.

## How it is deployed

The system runs inside the airline.
It reads the maintenance, crew and network systems and changes none of them.

Agents draft and people decide, by name.
The head of operations approves which aircraft moves where, and the crew controller confirms every crew change.

Every decision is recorded with the role, the time and a written reason.
So the next disruption starts from the last one, and the system learns which options held.

The rules are written as OaC, Ontology as Code.
The airline's own engineers can read them, test them against past disruptions and change them without waiting for a vendor.

## Why the airline owns it

These records describe a national carrier's fleet, crews and network, night by night.
They stay inside the airline and inside Pakistan.

An AI you rent learns for its vendor.
One you own learns for you, and every disruption it handles makes it sharper.

So the system runs on open weight models and software the airline owns, on its own hardware.
That is what [sovereign AI for Pakistan](/sovereign-ai/) means in practice.

## The reference design

CodeNinja Atoms has not yet published an airline design for Pakistan.
The nearest open design is the [passenger rail fleet design for Saudi Arabia](https://codeatoms.ai/passenger-rail-fleet-saudi-arabia/): vehicles, rotations, crews and maintenance as one governed model.

The reassignment system described here applies that pattern to an airline's aircraft.
More airline problems are gathered on [AI for airlines in Pakistan](/aviation/), and the [ninety day trial plan](/trial-plan/) shows how one would start.

This piece is written from public news reports and that open design; it describes a design, not a deployment.

## The goal

This is one problem in one institution.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
