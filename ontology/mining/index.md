Canonical: https://pakistanstack.com/ontology/mining/

Ontology for 

# Mining 

A remote site that keeps working when the link does not. Request a trial See Aineko work 

Built from real operations in Pakistan 

Do not start from an empty page. Start from an ontology your industry already uses. 1 reference design 15 objects modelled 13 typed links between them 7 sources of record read §01 Reference design 

## A remote mine on a satellite link 

Sovereign AI Reference Architectures for a Remote Mine on a Satellite Link in Pakistan. 

15 objects · Pakistan · DOI 10.5281/zenodo.24048581 Read the full design 

site 

### Construction area 

Source: The project controls system 

- Area code 

- Earthworks scope 

- Active work packages 

- Area supervisor 

site 

### Pad 

Source: The construction management and permit to work system 

- Pad number 

- Parent area 

- Open permits 

- sits in → Construction area 

record 

### Work package 

Source: The project controls system 

- Package number 

- Scope 

- Planned dates 

record 

### Permit 

Source: The construction management and permit to work system 

- Permit number 

- Pad 

- Crew 

- issued on → Pad 

- worked by → Crew 

actor 

### Crew 

Source: The camp and workforce management system 

- Crew id 

- Employer 

- Trade 

- works at → Pad 

actor 

### Worker 

Source: The camp and workforce management system 

- Worker id 

- Employer 

- Camp bed 

- occupies → Camp occupancy 

asset 

### Equipment unit 

Source: The equipment telematics and maintenance system 

- Unit number 

- Class 

- Running hours 

event 

### Fault 

Source: The equipment telematics and maintenance system 

- Fault code 

- Unit 

- Raised at 

- raised on → Equipment unit 

record 

### Work order 

Source: The equipment telematics and maintenance system 

- Work order number 

- Unit 

- Fault 

- belongs to → Work package 

- traces to → Fault 

- requires → Part 

material 

### Part 

Source: The supply and logistics tracking system 

- Part number 

- On site quantity 

asset 

### Convoy 

Source: The supply and logistics tracking system 

- Convoy id 

- Route 

- Planned arrival 

material 

### Consignment 

Source: The supply and logistics tracking system 

- Consignment number 

- Contents 

- Convoy 

- carried by → Convoy 

- fulfills → Work order 

- serves → Work package 

measure 

### Camp occupancy 

Source: The camp and workforce management system 

- Date 

- Beds occupied 

- Contractor headcount 

event 

### Incident 

Source: The health, safety and environment system 

- Incident id 

- Severity 

- Location 

- links to → Permit 

measure 

### Utility tag 

Source: The site historian for power and water 

- Tag id 

- Medium 

- Current value §02 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. By design, mining records stay with the operator, in Pakistan. These are the sources the designs above read from. The project controls system The construction management and permit to work system The camp and workforce management system The equipment telematics and maintenance system The supply and logistics tracking system The health, safety and environment system The site historian for power and water §03 Other industries 

## An ontology for every industry that runs Pakistan. Ontology for 

### Oil and Gas → Ontology for 

### Power and Utilities → Ontology for 

### Agriculture and Water → Ontology for 

### Steel and Fertilizer → Ontology for 

### Automotive and Manufacturing → 

Start here 

## Build your mining ontology in house. 

Built with your engineers and owned by your institution. What it learns about mining stays with the operator, in Pakistan. Request a trial See Aineko work
