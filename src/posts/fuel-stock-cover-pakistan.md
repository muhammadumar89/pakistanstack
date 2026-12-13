---
title: Twenty days of diesel, known every shift: AI for fuel depot stock cover in Pakistan
seo_title: AI for Fuel Depot Stock Cover in Pakistan
subtitle: Pakistan's rules ask every oil marketing company to hold twenty days of fuel. An AI the company owns reads its own tanks every shift, and the terminal manager decides what to uplift.
date: 2026-12-13
institution: Fuel distribution (oil marketing companies, public reports)
problem: Days of stock cover at each depot are counted after the fact, so a shortfall against the twenty day rule is found when it has already happened
source_url: https://tribune.com.pk/story/2628846/diesel-stocks-at-omcs-fall-below-20-day-cover
corroboration_url: https://propakistani.pk/2026/09/12/diesel-stocks-drop-below-20-day-supply-as-companies-fear-price-cuts/
architecture_url: https://codeatoms.ai/tank-gauge-integrity-pakistan/
cover_photo: /assets/blog/fuel-stock-cover-pakistan.jpg
cover_alt: A yellow fuel tanker truck parked under palm trees beside a road in Lahore on a clear winter morning
cover_credit: Photo: Muhammad Khawar Nazir, Lahore · Pexels
description: On 12 September 12 of Pakistan's 20 oil marketing companies held diesel below the 20 day rule. An AI the company owns keeps cover known every shift.
---
## The problem

On 12 September 2026, the [Express Tribune](https://tribune.com.pk/story/2628846/diesel-stocks-at-omcs-fall-below-20-day-cover) reported industry stock data on high speed diesel.
Twelve of Pakistan's twenty oil marketing companies held less than the twenty days of cover the rules require.

[ProPakistani](https://propakistani.pk/2026/09/12/diesel-stocks-drop-below-20-day-supply-as-companies-fear-price-cuts/) reported the same count the same day.
Several companies held cover in single digits, and the lowest held one day.

Both reports give the same reason: pricing uncertainty, liquidity and claims held up, not a shortage of diesel in the supply chain.
Every one of those is a decision a company makes about when and how much to uplift.

## How it runs today

Stock cover is a number reported up the chain from tank dips, gauge readings, receipts and dispatches.
Each depot keeps its own records, and the company sees its days of cover after the numbers are compiled.

So the question a manager needs answered every shift, how many days do we hold here and what happens if we wait, is answered days later.

## What the AI does

The company writes its depots down as an ontology: every tank, gauge, receipt, dispatch and the twenty day rule itself, as code in its own repository.
Aineko, our coding agent, builds it with the company's own engineers.

Each shift, agents reconcile the gauge levels with receipts and dispatches, flag every gap the books cannot explain, and compute the days of cover at each depot.
When a depot is heading under the rule, an agent drafts the uplift, with the cost of waiting and the cost of buying now set side by side.

## How it is deployed

It runs on the company's own servers, on models it holds, inside Pakistan.
The terminal manager approves, changes or rejects every draft, and each decision is on the record with the manager's reason.

The [tank gauging integrity design](https://codeatoms.ai/tank-gauge-integrity-pakistan/) for a fuel terminal in Pakistan shows the gauge layer this rests on.
The [ninety day trial plan](/trial-plan/) shows how one depot goes from modelled to measured in thirteen weeks.

## Why the company owns it

The stock position of a fuel company is commercially sensitive and a matter of national supply.
It stays on the company's own hardware, and what the system learns improves the company's own models.

## The value

A twenty day rule met by a decision every shift, not discovered in a monthly report.
Gaps between gauges and books found the shift they happen.

Our ambitious goal is to save $2 billion in automated decision making.
Every depot that decides its own cover on the record is one step toward it.
