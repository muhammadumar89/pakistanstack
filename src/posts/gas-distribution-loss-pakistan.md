---
title: Find the leak, not the street: AI for gas distribution losses in Pakistan
seo_title: AI for Gas Distribution Losses in Pakistan
subtitle: A leak and a theft look the same on paper. An AI the gas company owns can tell them apart.
date: 2026-12-04
institution: Gas distribution
problem: Gas bought and gas billed do not match, and the gap is found drive by drive across a whole network
source_url: https://dps.psx.com.pk/download/document/290308.pdf
corroboration_url: https://pakera.pk/ufg-gas-losses-sngpl-ssgc-who-pays-pakistan-2026/
architecture_url: https://codeatoms.ai/dc-interference-gas-pipelines-pakistan/
ontology_url: /ontology/oil-and-gas/
video_url: https://www.linkedin.com/feed/update/urn:li:activity:7534280587482738689/
cover_photo: /assets/blog/gas-distribution-loss-pakistan.jpg
cover_alt: An aerial view of dense city blocks in Karachi, Pakistan, the largest city on the southern gas network
cover_credit: Photo: Tahamie Farooqui, Karachi · Pexels
description: SSGC lost 11.99 percent of the gas it bought in one quarter. An AI a gas company owns finds the pipe or connection losing it, area by area, every day.
---
> In three months, SSGC lost 11.99 percent of the gas it bought.
> 7,348 million cubic feet, lost to leaks, theft and faulty meters.

> Part of that loss sits inside every gas bill.
> The rest, Rs 3,042 million this quarter, came out of the company.

> Today, crews hunt for theft drive by drive.
> This quarter they cut about 29,031 illegal connections.

> Meters, pipes and bills sit in separate records.
> No one sees the whole network.

> So a leak and a theft look the same, gas in and no bill out.
> This is work AI can do.

> It matches gas sent into each area with gas billed, every day.
> It points to the pipe or connection losing gas. An engineer approves every action.

> The network and billing records stay inside the company, inside Pakistan.
> An AI you own learns every month. A rented one learns for its vendor.

> Pakistan Stack aims to save $2 billion in automated decision making.

Those are the lines of [our film on this problem](https://www.linkedin.com/feed/update/urn:li:activity:7534280587482738689/).
What follows is the problem, how it runs today, and the design that solves it.

## The problem

Sui Southern Gas Company supplies Sindh and Balochistan.
In its [accounts for the quarter ended 30 September 2026](https://dps.psx.com.pk/download/document/290308.pdf), filed with the Pakistan Stock Exchange, its directors put unaccounted for gas at 7,348 million cubic feet, or 11.99 percent.

Unaccounted for gas is gas a company buys and never bills.
It leaks from old pipes, it is taken through illegal connections, or a faulty meter fails to count it.

The figure is moving the right way.
A year earlier it was 8,582 million cubic feet, or 12.08 percent, and in Sindh the company held it at 8.2 percent.

The cost is still large.
The same accounts record Rs 3,042 million of loss above the regulator's limit absorbed by the company in the quarter, against Rs 4,677 million a year earlier.

Loss inside the limit is part of the cost used to set gas prices, as [Pakistan Era explained](https://pakera.pk/ufg-gas-losses-sngpl-ssgc-who-pays-pakistan-2026/) on 3 December 2026 from the same filings.
So every paying household carries a share of it.

## How it runs today

The company meters the gas that enters its network and the gas each customer is billed for.
The gap is read for a region, over a quarter.

Where inside the region the gas went is found in the field.
In those three months, the directors report, drives disconnected about 29,031 illegal connections and crews rehabilitated about 510 km of the distribution network.

Meter readings, the pipe network map, billing and the record of each drive sit in separate systems.
A leak and a theft both show up as the same thing, gas in and no bill out.

## What the AI does

It balances gas sent into each area against gas billed in that area, every day.
When an area's balance crosses its threshold, it joins the pressure readings, the age and material of the pipe, the meter history and the billing record into one ranked list of likely causes.

So the answer comes down to a pipe or a connection.
A steady loss on an old segment points to a leak, and a loss that follows one connection's hours points to theft or a meter fault.

Crews go to the place the evidence names.
The street that pays keeps its supply, and the company spends its rehabilitation budget on the segments that lose the most gas.

## How it is deployed

Each gas company runs its own system over its own network and billing records.
It reads the systems the company already runs and changes none of them.

Agents draft and people decide, by name.
The distribution zone engineer approves the ranked causes and each site visit, the measurement officer approves any meter finding, and the billing officer approves any correction to an account.

Every approval is recorded with the role, the time and a written reason.
Every confirmed cause becomes the record the next ranking reads.

## Why the company owns it

Those records map every pipe under a city and every household's payments.
They stay inside the company and inside Pakistan.

An AI you rent learns for its vendor.
One you own learns for you, and every month makes it sharper.

So the system runs inside the company, air gapped where it needs to be, on open weight models and software it owns.

## The reference design

The gas balance follows the same pattern as our published design for power, the [Sovereign AI Architecture for Distribution Loss and Theft Reduction in Pakistan](https://codeatoms.ai/distribution-loss-theft-pakistan/).
For the pipes themselves, our open design for gas pipeline integrity in Pakistan is [Corridor Guard](https://codeatoms.ai/dc-interference-gas-pipelines-pakistan/).

The object model both draw on is the [Pakistan Stack ontology for Oil and Gas](/ontology/oil-and-gas/).
This piece is written from public filings and those open designs.

## The goal

This is one problem in one industry.
Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI, with autonomy for every institution and less bureaucracy in every decision.

Our ambitious goal is to save $2 billion in automated decision making.
