---
title: Restart the pumps without bursting the lines: AI for water pumping at Karachi
seo_title: AI for Water Pumping Stations in Pakistan
subtitle: On 8 December a power breakdown at three pumping stations cut Karachi's water by about 50 million gallons a day, and two main lines burst. An AI the water corporation holds drafts the safe restart, and the shift engineer decides.
date: 2026-12-16
institution: City water and sewerage (public reports)
problem: When power trips at the bulk pumping stations, pumps stop and restart without one view of the lines they feed, so a power fault can become a burst main and days of shortage
source_url: https://tribune.com.pk/story/2644849/water-supply-to-city-yet-to-return-to-normal
corroboration_url: https://citynews.com.pk/power-breakdown-at-dhabeji-gharo-and-pipri-pumping-stations-disrupts-karachis-water-supply/
architecture_url: https://codeatoms.ai/water-utility-ontology-us/
cover_photo: /assets/blog/karachi-water-pumping-power-pakistan.jpg
cover_alt: A tall concrete water tower against a clear sky at the edge of a new neighbourhood in Bahawalpur
cover_credit: Photo: Ejaz Ahmed, Bahawalpur · Pexels
description: A power breakdown at three Karachi pumping stations burst two main lines. An AI the water corporation holds drafts the safe restart; an engineer decides.
---
## The problem

At 7:05 on the morning of 8 December 2026, power failed at three pumping stations that feed Karachi: Dhabeji, Gharo and Pipri, [CityNews reported](https://citynews.com.pk/power-breakdown-at-dhabeji-gharo-and-pipri-pumping-stations-disrupts-karachis-water-supply/).
Two main concrete pipelines from Dhabeji were damaged, and the city's supply of about 650 million gallons a day fell by about 50 million.

Two days later, [The Express Tribune](https://tribune.com.pk/story/2644849/water-supply-to-city-yet-to-return-to-normal) reported that supply had still not returned to normal.
Lines No. 1 and 2 had reportedly burst after the disruption, and neighbourhoods from Korangi to Lyari were short of water.

[The Express Tribune](https://tribune.com.pk/story/2645023/repair-work-on-water-pipeline-remains-incomplete) described the repair on 11 December: close the main valve, lower the forebay gate, drain the line, cut out the damaged section and fit new steel pipe.
Full supply from Dhabeji was restored on 12 December, the corporation [told Dialogue Pakistan](https://www.dialoguepakistan.com/en/pakistan/water-supply-from-dhabeji-restored-to-karachi--says-kwsc).

## How it runs today

Power, pumps and pipelines are watched by different people on different screens.
When the power trips, every pump stops at once, and the restart is called by phone and by experience.

The pressure each line can take, its age, its last repair and the valves that protect it sit in separate records.
So nobody sees, in the minute that matters, which line is at risk when the water starts moving again.

## What the AI does

The water corporation writes its bulk supply down as an ontology: every pumping station, pump, power feed, main line, valve, forebay and reservoir, as code in its own repository.
Aineko, our coding agent, builds it with the corporation's own engineers.

When a power feed trips, an agent reads the pumps that stopped, the lines they feed and each line's record, and drafts the restart order: which pumps first, which valves to set, how fast to bring each line back.
Where a line is weak, the draft says so, with its last repair beside it.

## How it is deployed

It runs on the corporation's own servers, on models it holds, inside Pakistan.
The shift engineer at the pumping station approves, changes or rejects every restart order, and each decision is on the record with the engineer's reason.

The [water utility ontology design](https://codeatoms.ai/water-utility-ontology-us/) shows how pumps, lines, maintenance and telemetry become one governed model.
The operation here is written for Karachi; the [agriculture and water ontology](/ontology/agriculture-and-water/) carries the same objects for Pakistan.
The [ninety day trial plan](/trial-plan/build/) shows how one station goes from modelled to measured in thirteen weeks.

## Why the corporation owns it

The map of a city's bulk water supply is critical national infrastructure.
It stays on the corporation's own hardware, and what the system learns from every trip and every restart improves its own models.

## The value

Lines restarted without a burst, measured against the corporation's own record of trips.
Shortage counted in hours, not days.

Our ambitious goal is to save $2 billion in automated decision making.
Every restart drafted before the next trip is one step toward it.
