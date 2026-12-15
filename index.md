Canonical: https://pakistanstack.com/

## What is Pakistan Stack?

Pakistan Stack (pakistanstack.com) is an AI platform built by CodeNinja Atoms to transform the state owned enterprises and government institutions of Pakistan with AI. Each institution holds its own models, data, decisions and learning, inside Pakistan. Our ambitious goal is to save $2 billion in automated decision making.

Pakistan Stack 

# Transforming the state owned enterprises and government institutions of Pakistan. 

Our ambitious goal is to save $2 billion in automated decision making. 

Sovereign models. Deployed inside your walls. Request a trial See Aineko work 

Hover the graph · every point is an ontology object Scroll to explore ↓ §01 Sovereignty 

## Pakistan's institutions should own the AI that runs them. 

Sovereignty in AI means the country holds every part of the system that decides for it. The models, the hardware, the records, the rules and the learning stay with the institution, inside Pakistan and under Pakistani law. Pakistan Stack is built so that each part is owned here. 

What sovereignty means for Pakistan 

01 Hold 

### Models, compute and data, inside Pakistan 

Open weight models the institution holds and can inspect, served from hardware it owns, on premises or air gapped. The system is built so that its records stay inside its walls, under Pakistani law. 

02 Govern 

### Meaning and decisions, written by the institution 

The ontology is the institution written down as code it owns. Agents act on rules the institution wrote. A named officer approves each consequential action, and every action is on the record. 

03 Keep 

### Learning, talent and continuity, kept in the country 

What the system learns stays with the institution and improves its own models. It is built with Pakistani engineers, who own it and can read all of it. There is no license to renew, and a better model drops in underneath. Sovereign AI for Pakistan The four sovereign layers 

## Why we are building Pakistan Stack. 

Muhammad Umar · Cofounder, Pakistan Stack §02 From the blog 

## One problem at a time, solved in the open. 

Each post takes one public problem at a Pakistani institution and shows the design that solves it. Each design is one the institution can build and own. Read the blog 15 December 2026 · Port and shipping (public reports) 

### Berth the ship the yard can take: AI for berth and yard planning at Karachi Port 

About fifteen ships waited off Karachi Port for a dry cargo berth in December. An AI the port holds plans berth and yard together, a planner decides. → 14 December 2026 · Gas transmission and distribution (public reports) 

### Dig without striking gas: AI for excavation near high pressure gas lines in Karachi 

On 12 December digging in Karachi broke a 12 inch high pressure gas line near two hospitals. An AI the gas company owns checks every dig before it starts. → 13 December 2026 · Fuel distribution (oil marketing companies, public reports) 

### Twenty days of diesel, known every shift: AI for fuel depot stock cover in Pakistan 

On 12 September 12 of Pakistan's 20 oil marketing companies held diesel below the 20 day rule. An AI the company owns keeps cover known every shift. → 

Meet Aineko 

## Describe your operation. Aineko builds the ontology. 

Aineko is the coding agent inside Hyper Ontology. Tell it how your business works and it writes the objects, the lifecycles and the working application, while your engineers review every step. The code it writes belongs to the institution. Hyper Ontology · Mining Safety ✦ Aineko open weights · on premises 

Semantics Modelled Haul Truck, Shovel Loader, Fixed Camera and Maintenance Work Order, and linked each order to the equipment it affects. Meaning Recorded that your teams also say Repair Ticket and Service Order. Kinetics Wrote the lifecycle. Work can only start on an assigned order. Agents Opened the gateway, so other agents follow the same rule. Application Built the application from the ontology. Ready for your review. 

Ask anything or type @ to mention a tab or module Suggest the next module Analyse this app Explain this app 

Maintenance Work Order 

Also known as Repair Ticket Service Order · Domain: Operations and Maintenance workOrderNumber Single line label faultDescription Text orderStatus Choice governed priorityLevel Choice affectedHaulTruck Link → Haul Truck affectedShovelLoader Link → Shovel Loader faultyCamera Link → Fixed Camera 

Lifecycle of a Maintenance Work Order 

The server enforces every move. Nothing else is allowed. unassigned Assign assigned Start Work in_progress Complete completed in_progress Wait for Parts waiting_on_parts Start Work in_progress any open state Cancel cancelled 

Agents read the ontology before they act 

What exists · what it means · what may be called Call Start work on the work order Refused Cannot 'Start Work': orderStatus is 'unassigned', allowed from: assigned, waiting_on_parts Call Assign the work order Done unassigned → assigned Call Start work on the work order Done assigned → in_progress 

Ontology as Code 

Versioned, reviewed and run like everything else your engineers own src/
 models/ every object
 modules/ an API per object
 kinetics/ lifecycle rules
 validation/ every request
 mcp/ gateway for agents
 migrations/
 seeders/ // kinetics/maintenanceWorkOrder.ts if (order.orderStatus !== 'unassigned' ) {
 throw badRequest(
 `Cannot 'Assign': orderStatus is
 '${order.orderStatus}'`,
 'KINETICS_INVALID_TRANSITION');
}
return order.update(
 { orderStatus: 'assigned' }); 

Illustrative session · a mining safety ontology built on Hyper Ontology 

The idea 

What databases are to humans, ontologies are to agents. 

A database stores rows for people who already know what they mean. An ontology holds the meaning itself: the things your business runs on, how they connect and what may be done to them. Give an agent a database and it guesses. Give it an ontology and it resolves. An institution that owns its ontology owns the meaning its agents work from. How it works Our point of view Ontologies by industry 11 reference designs for Pakistan 6 industries modelled 154 ontology objects published 11 papers, each with a DOI 

Open research by CodeNinja Atoms. Open papers, open object models, open data. 

For enterprise engineering teams 

## The foundation for your ontology factory. 

Model, build, review and ship the software your operation runs on, with coding agents that work from your ontology. The capacity to build it stays in Pakistan. 

01 Control 

### Sovereign, open weight intelligence 

Control where the system runs, how it learns and which models it uses. Nothing leaves your perimeter. 

02 Governance 

### Trusted, governed change 

Every action routes to a rule, a model or a person. Every change to the model is reviewed before it reaches the business. 

03 Value 

### Software you own outright 

What your team builds stays an asset on your books: the ontology, the applications and the memory. §03 The platform 

## One agent, one ontology, and everything built on it. 

Each part has its own page. Start with Aineko to watch an ontology being built. Each part serves one end: an institution that owns its AI. The coding agent 

### Aineko → The ontology 

### Hyper Ontology → Agents and memory 

### Pragma and Engram → For your engineers 

### Developers → The four layers 

### The Stack → 

What changes · State owned enterprises and government institutions 

## Autonomy for every institution. Bureaucracy out of every decision. 

One governed picture of the operation. Agents decide what the rules already cover. People decide the rest. By design, that picture stays inside the institution, inside Pakistan. 

A decision today Section Deputy Director Finance Audit Board Chair 

Seven approvals, one after another. 

A decision on an ontology Event Rule Decision 

The rule decides. People sign the exceptions. Every step is on the record. 

Autonomy 

### Institutions that run themselves 

Your own teams model the operation and own the ontology. No dependence on software you cannot read or change. 

Less bureaucracy 

### Rules in place of approval chains 

Approvals, lifecycles and permissions become kinetics. Routine cases close on the rule. Only real exceptions reach a person. 

Automated decisions 

### Millions of dollars, decided on the record 

Procurement, billing, maintenance and losses decided by governed rules and agents, each traceable to the rule, the data and the person accountable. §04 Point of view 

## Enterprise software is not a coding problem. It is a meaning problem. 

Agents can already write code faster than any team. What they cannot know is what an order, a meter or a work permit means inside your company. That knowledge is the real asset, and today it lives in vendor schemas and in people's heads. It belongs with the institution, in Pakistan, as code it owns. 

01 

### Code is no longer the bottleneck. Meaning is. 

The teams that win will be the ones whose agents understand the business they are building for. 

02 

### Agents without an ontology produce more software, not better operations. 

Speed pointed at the wrong model only gets you to the wrong system sooner. 

03 

### The model of your business belongs on your balance sheet. 

It should be an asset your engineers own and improve, never a license you renew. §05 Build, never rent 

## The software you buy was modelled on someone else's business. 

An imported platform arrives with its own idea of an order, a customer and a shift. You pay to bend your company to fit it, then pay again every year to keep it. With coding agents, building your own model is now the cheaper path. Buying a platform Pakistan Stack Model The vendor's objects Your objects, your words Ownership A license you renew Ontology as Code, in your repository Talent Their consultants fly in Your engineers, with agents Data Leaves your perimeter Never leaves your walls Models A rented endpoint abroad Open weights on your hardware Learning Improves the vendor's product Stays in your memory and your models Change Wait for their roadmap Ship it this week Continuity Ends when the license ends A better model drops in, and the learning is kept 

§06 · Ontologies by industry 

## An ontology for every industry that runs Pakistan. 

Each one starts from a reference design built for a Pakistani operation and published in the open: what to sense, where each model runs, what the object model holds and who approves every action. The institution takes the design and owns what it builds from it. 

01 · Ontology for 

### Oil and Gas 

Safety, storage and pipelines on one model, from the incident register to the tank farm. 

Objects Operating Facility HSE Incident Near Miss Report Corrective Action Fuel Tank Radar Tank Gauge Gauge Reading HSE Work Permit Cathodic Protection System CP Test Point Mitigation Measure 

Reference designs Sovereign HSE Watch → Tank gauging integrity for a fuel terminal → Corridor Guard for gas pipelines → Open the full ontology → 

02 · Ontology for 

### Power and Utilities 

The network and the plant in one picture, from the grid station down to the meter. 

Objects Grid Station Feeder Transformer Meter Billing Account Tamper Event Theft Case Recovery Steam Turbine Condition Anomaly Alert Condition Work Order 

Reference designs Distribution loss and theft reduction → Turbine Island Watch → Open the full ontology → 

03 · Ontology for 

### Agriculture and Water 

Canals and fields as living objects, from the barrage to the crop cycle. 

Objects Barrage Head Regulator Main Canal Distributary Outlet Rotation Indent Release Field Crop Cycle Sensor Reading 

Reference designs Canal irrigation water allocation → Field Ledger farm data dashboard → Open the full ontology → 

04 · Ontology for 

### Mining 

A remote site that keeps working when the link does not. 

Objects Construction Area Pad Work Package Permit Crew Equipment Unit Fault Work Order Convoy Consignment Camp Occupancy Incident 

Reference designs A remote mine on a satellite link → Open the full ontology → 

05 · Ontology for 

### Steel and Fertilizer 

Heavy process plants, from the historian tag to the weighbridge. 

Objects Process Unit Equipment Historian Tag Trip Restart Corrosion Reading Work Order Production Count Event Declared Production Discrepancy Case Weighbridge Record 

Reference designs Fertilizer plant reliability → Steel Count Ledger → Open the full ontology → 

06 · Ontology for 

### Automotive and Manufacturing 

Every body, weld and torque result traced from the station to the supplier lot. 

Objects Vehicle Body Station Weld Point Sealer Bead Torque Result Supplier Lot Defect Repair Ticket Corrective Action 

Reference designs Weld and assembly quality in a vehicle plant → Open the full ontology → 

Start here 

## Bring one operation and one team. Ship your first ontology. 

Start with a guided trial on your own data, inside your own walls. Request a trial See Aineko work
