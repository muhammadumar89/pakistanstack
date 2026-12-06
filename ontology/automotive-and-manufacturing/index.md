Canonical: https://pakistanstack.com/ontology/automotive-and-manufacturing/

Ontology for 

# Automotive and Manufacturing 

Every body, weld and torque result traced from the station to the supplier lot. Request a trial See Aineko work 

Built from real operations in Pakistan 

Do not start from an empty page. Start from an ontology your industry already uses. 1 reference design 16 objects modelled 12 typed links between them 5 sources of record read §01 Reference design 

## Weld and assembly quality in a vehicle plant 

Physical AI System Design for Weld and Assembly Quality in a Vehicle Plant in Pakistan. 

16 objects · Pakistan · DOI 10.5281/zenodo.24048589 Read the full design 

asset 

### Vehicle 

Source: Manufacturing execution system 

- VIN 

- Model and variant 

- Kit lot 

- End of line result In build Complete Hold Released 

asset 

### Body 

Source: Manufacturing execution system 

- Body number 

- Weld point count 

- Sealer result 

- carries → Weld point 

- carries → Sealer bead 

- inspected by → Body shop quality inspector 

site 

### Station 

Source: Manufacturing execution system 

- Station id 

- Zone 

- Line 

event 

### Operation 

Source: Manufacturing execution system 

- Operation id 

- Start and end time 

- Body number 

- works on → Body 

measure 

### Weld point 

Source: Robot and weld controller logs 

- Weld point id 

- Nominal position 

- Weld current 

- checked by → Body shop quality inspector 

measure 

### Sealer bead 

Source: Robot and weld controller logs 

- Bead id 

- Nominal path 

- Anomaly score 

measure 

### Torque result 

Source: Torque tool controllers 

- Fastener id 

- Nominal torque 

- Measured torque 

asset 

### Part 

Source: Supplier parts receiving records 

- Part number 

- Localisation status 

- Local value addition 

- arrives in → Supplier lot 

record 

### Supplier lot 

Source: Supplier parts receiving records 

- Lot id 

- Supplier 

- Delivery date 

- accumulates → Defect 

- traced to → Defect class 

event 

### Defect 

Source: Quality management system 

- Defect id 

- Class 

- Body number Flagged Confirmed Dismissed 

- classified as → Defect class 

- found on → Body 

record 

### Defect class 

Source: Quality management system 

- Class code 

- Description 

- Parent standard clause 

record 

### Repair ticket 

Source: Quality management system 

- Ticket id 

- Defect reference 

- Repair bay minutes Draft Approved 

- resolves → Defect 

record 

### Audit finding 

Source: Quality management system 

- Finding id 

- Auditor 

- Clause 

record 

### Corrective action 

Source: Quality management system 

- Action id 

- Supplier lot reference 

- Owner 

- opened on → Supplier lot 

actor 

### Body shop quality inspector 

- Name 

- Shift 

actor 

### Quality manager 

- Name 

- Approval authority 

- Open corrective actions §02 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. By design, automotive and manufacturing records stay with the operator, in Pakistan. These are the sources the designs above read from. Manufacturing execution system Robot and weld controller logs Torque tool controllers Supplier parts receiving records Quality management system §03 Other industries 

## An ontology for every industry that runs Pakistan. Ontology for 

### Oil and Gas → Ontology for 

### Power and Utilities → Ontology for 

### Agriculture and Water → Ontology for 

### Mining → Ontology for 

### Steel and Fertilizer → 

Start here 

## Build your automotive and manufacturing ontology in house. 

Built with your engineers and owned by your institution. What it learns about automotive and manufacturing stays with the operator, in Pakistan. Request a trial See Aineko work
