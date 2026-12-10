---
title: Find the weak point first: AI for railway derailments in Pakistan
seo_title: AI for Railway Derailments in Pakistan
subtitle: The same express left the track at the same Lahore yard three times in eleven days, then again at Kotri. A railway that owns its AI reads every derailment side by side and sees the weak point before the next train does.
date: 2026-12-10
institution: National railway (public reports)
problem: Each derailment gets its own inquiry, while track, coach and train records sit with separate teams, so no one sees what the derailments share
source_url: https://www.dawn.com/news/2048865
corroboration_url: https://www.express.pk/story/2847523/shalimar-express-derails-for-third-time-in-11-days-at-lahore-railway-station-2847523
architecture_url: https://codeatoms.ai/rail-fleet-condition-monitoring-us/
cover_photo: /assets/blog/railway-derailments-pakistan.jpg
cover_alt: Diesel locomotives parked outside the red brick loco shed at Multan, Pakistan
cover_credit: Photo: photomandi, Multan · Pexels
description: The Shalimar Express derailed three times in 11 days at Lahore, then at Kotri. A railway that owns its AI sees the weak point before the next train.
---
> On Dec 3, the Shalimar Express left the track at Lahore station, its third derailment in 11 days.

> On Dec 6, three of its coaches left the track again at Kotri, and the main line stopped.

> No one was hurt. But a train that keeps leaving the track is a warning about the next one.

> Today, each derailment gets its own inquiry.

> The track team knows the rails, the workshop knows the coaches, the control office knows the trains.

> No one of them sees every derailment side by side.

> This is work AI can do.

> It reads every derailment, track inspection and coach repair together, and finds what they share.

> So engineers see the weak point before the next train reaches it.

> A named divisional engineer approves every speed limit and every repair.

> The rules live in OaC, Ontology as Code, that the railway owns and can test.

> Trains run for decades. AI models change every year.

> When a better model ships, the railway swaps it and keeps everything it learned, inside Pakistan.

> An AI you rent learns for its vendor. An AI the railway owns learns for the railway.

> Pakistan Stack is transforming Pakistan's state owned enterprises with AI, to save $2 billion in automated decision making.

Those are the lines of our film on this problem.
What follows is the problem, how it runs today, and the design that solves it.

## The problem

On 2 December 2026, [Dawn](https://www.dawn.com/news/2048402) reported that the Shalimar Express derailed near Do Moria Pul as it entered the Lahore station yard on the Tuesday morning.
On 4 December, [Dawn](https://www.dawn.com/news/2048865) reported that the same train went off the track again on the Thursday, in the Lahore station yard near the Parcel Office.

[Express](https://www.express.pk/story/2847523/shalimar-express-derails-for-third-time-in-11-days-at-lahore-railway-station-2847523) counted three derailments of the train in 11 days at the same point entering Lahore station: 22 November, 1 December and 3 December.
On 6 December, [Dunya](https://dunya.com.pk/index.php/pakistan/2026-12-06/2752775) reported three of its coaches derailed at Kotri and main line traffic was suspended.

No one was hurt in any of them, and every report says so.
Four derailments of one train in about two weeks is still a pattern worth reading before the fifth.

## How it runs today

Each derailment is handled on its own.
A team goes to the site, the line is restored, and an inquiry looks at that one event.

The evidence that would connect them sits in different places.
The track team holds the inspection records of the rails and points, the workshop holds the repair history of each coach, and the control office holds the train running data.

So the question that matters most is the hardest one to answer.
What do these four derailments have in common, and where will the next one happen?

## What the AI does

It keeps one model of the railway.
Every stretch of track, every set of points, every coach, every inspection and every derailment is a linked object in it.

When a train leaves the track, it reads the new event beside every earlier one.
It shows what they share: the same point, the same coach type, the same speed band, an inspection finding that was never closed.

It ranks the weak points by risk.
A set of points where one train derailed three times comes first, with the inspections and repairs behind it shown beside the flag.

It makes no claim an engineer cannot check.
Every finding links to the records it came from.

## How it is deployed

The system runs inside the railway, on hardware the railway controls.
The track, fleet and running records stay inside the railway and inside Pakistan.

Agents draft and people decide, by name.
A named divisional engineer approves every speed limit and every repair before it takes effect.

Every decision is recorded with the role, the time and a written reason.
So the next inquiry starts from everything the last one learned.

The rules are written as OaC, Ontology as Code.
The railway's engineers can read them, test them against past derailments and change them without waiting for a vendor.

## Why the railway owns it

Trains and track run for decades.
AI models change every year.

When a better open weight model ships, the railway swaps it in and keeps the ontology, the rules and the decision history it built.
An AI you rent learns for its vendor; an AI the railway owns learns for the railway.

That is what [sovereign AI for Pakistan](/sovereign-ai/) means in practice.
The same approach serves [AI for state owned enterprises](/ai-for-state-owned-enterprises/) wherever assets run for decades.

## The reference design

Our open design for this problem is [Rail Fleet Condition Monitoring](https://codeatoms.ai/rail-fleet-condition-monitoring-us/).
It was drawn for a railway in the United States; the pattern of track, fleet and approvals as one governed model applies to a railway in Pakistan.

This piece is written from public news reports and that open design.

## The goal

This is one problem in one kind of institution.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
