---
title: Count every billet: AI for production monitoring in Pakistan
seo_title: AI for Production Monitoring in Pakistan
subtitle: Cameras on a mill line produce footage. An AI the tax authority owns turns that footage into a count, a match and a case an officer can decide.
date: 2026-12-07
institution: Tax administration
problem: Production counts, weighbridge weights and sales tax returns are read apart, so the gap between what a mill makes and what it declares is found late
source_url: https://www.brecorder.com/news/40451473/specified-goods-fbr-to-set-up-ccu-for-production-e-monitoring
corroboration_url: https://thestandard.com.pk/fbr-directs-iron-steel-manufacturers-to-install-monitoring-systems/
architecture_url: https://codeatoms.ai/steel-production-count-pakistan/
ontology_url: /ontology/steel-and-fertilizer/
cover_photo: /assets/blog/steel-production-count-pakistan.jpg
cover_alt: Storage tanks, pipe racks and steel structures at an industrial plant in Faisalabad, Pakistan, under a clear sky
cover_credit: Photo: Breezy Border, Faisalabad · Pexels
description: On 30 November the Federal Board of Revenue decided to build a Central Control Unit. An AI it owns counts every billet and builds each case for an officer.
---
> On Nov 30, Pakistan's tax authority decided to build a Central Control Unit to watch production at factories and act on every alert.

> Steel mills had been ordered to put cameras on their lines to count every billet and bar they make.

> The aim is to close the gap between what a mill makes and what it declares.

> Every ton that leaves a mill undeclared is sales tax Pakistan never collects.

> Today, officers check output against returns, invoices and weighbridge slips.

> Cameras alone do not close the gap. Someone still has to read what they see, line by line.

> This is work AI can do.

> It can count every billet at the caster and every bar at the cooling bed, and match the count to the weighbridge.

> When counted and declared do not match, it builds the case with the footage behind it.

> A named Inland Revenue officer reviews every case and decides what goes to the mill.

> The counting rules live in OaC, Ontology as Code, that the authority owns and can test.

> The records stay inside the authority and inside Pakistan.
> An AI you rent learns for its vendor. An AI you own learns for you.

> Pakistan Stack is transforming Pakistan's state owned enterprises and government institutions with AI, to save $2 billion in automated decision making.

Those are the lines of our film on this problem.
What follows is the problem, how it runs today, and the design that solves it.

## The problem

On Monday 30 November 2026, the Federal Board of Revenue decided to establish a Central Control Unit, as [Business Recorder](https://www.brecorder.com/news/40451473/specified-goods-fbr-to-set-up-ccu-for-production-e-monitoring) reported on 1 December.
The unit will view and analyse the electronic monitoring of production and respond to the alerts the system raises.

The decision came through SRO 2328(I)/2026, which amends the Sales Tax Rules, 2006.
By the same report, the unit will have its own servers and data storage, display screens and the software to keep a daily record of the goods it monitors.

Steel was already on the list.
On 27 October, [The Standard](https://thestandard.com.pk/fbr-directs-iron-steel-manufacturers-to-install-monitoring-systems/) reported that iron and steel manufacturers were ordered to install production monitoring on every active line by 30 December 2026.

That order describes the count in detail.
Billets and ingots are counted at the caster or the cooling area, finished bars are counted at the cooling bed, and the dispatch weighbridge records what leaves the gate.

The system then compares the weight that left with the production it counted, and flags a gap beyond the tolerance the Board sets.
All of it is sent to the Central Control Unit as it happens.

Steel is one sector of several.
On 3 December, [Business Recorder](https://www.brecorder.com/news/40451847) reported the same kind of order for edible oil and ghee plants, with video analytics counting every filled unit.

## How it runs today

A production count is only useful when it meets the other records.
The count comes from the line, the weight comes from the weighbridge, and the declared figure comes from the sales tax return.

Each record is kept for its own purpose.
An officer who wants the whole picture for one mill and one month has to bring the three together by hand.

The new rules add a great deal of evidence.
Every line in every mill will send counts, footage, events and alerts to one room.

That is the right step.
The question it raises is who reads all of it, every day, for every mill, and turns an alert into a case that stands.

## What the AI does

It keeps one record for every mill, line and shift.
Into that record go the count at the caster, the count at the cooling bed, the weighbridge weights and the figures the mill declares.

It reads them together, all the time.
When counted and declared do not match, it works out where the gap opens: at the line, at the gate or in the return.

Then it builds the case.
The case names the mill, the line, the period and the size of the gap, with the footage and the weighbridge entries behind each number.

It also watches the monitoring itself.
A stoppage, a gap in the data or a camera that has been blocked is raised with the time it began and what the line was making.

The officer sees a short ranked list, with the strongest case at the top.
It makes no claim about any one mill, and it treats every alert as a question until a person has looked.

## How it is deployed

The system runs inside the authority, on the servers the Central Control Unit already plans to have.
It reads the counts, footage and returns and changes none of them.

Agents draft and people decide, by name.
An Inland Revenue officer reviews each case, and the Commissioner Inland Revenue decides what goes to the mill, after the hearing the rules give every manufacturer.

Every decision is recorded with the role, the time and a written reason.
So the next officer inherits the reasoning, and the system learns which cases held.

The counting rules are written as OaC, Ontology as Code.
The authority can read them, test them against a controlled sample from a real line, and change a tolerance without waiting for a vendor.

## Why the authority owns it

These records show what every mill in the country makes, hour by hour.
They stay inside the authority and inside Pakistan.

An AI you rent learns for its vendor.
One you own learns for you, and every decided case makes it sharper.

So the system runs inside the authority, air gapped where it needs to be, on open weight models and software it owns.
That is what [sovereign AI for Pakistan](/sovereign-ai/) means in practice.

## The reference design

Our open design for this problem is [Steel Count Ledger: Independently Counted Production for Every Steel Mill in Pakistan](https://codeatoms.ai/steel-production-count-pakistan/).
It covers one production ontology, counting at the line, reasoning at the centre, and named people who approve.

The object model it draws on is the [Pakistan Stack ontology for Steel and Fertilizer](/ontology/steel-and-fertilizer/).
The same pattern serves every [government institution](/ai-for-government/) that has to turn a stream of alerts into decisions.

This piece is written from public news reports and that open design.

## The goal

This is one problem in one institution.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
