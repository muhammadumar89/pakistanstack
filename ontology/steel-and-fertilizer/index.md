Canonical: https://pakistanstack.com/ontology/steel-and-fertilizer/

Ontology for 

# Steel and Fertilizer 

Heavy process plants, from the historian tag to the weighbridge. Request a trial See Aineko work 

Built from real operations in Pakistan 

Do not start from an empty page. Start from an ontology your industry already uses. 2 reference designs 28 objects modelled 22 typed links between them 15 sources of record read §01 Reference design 

## Fertilizer plant reliability 

Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan. 

14 objects · Pakistan · DOI 10.5281/zenodo.24048577 Read the full design 

asset 

### Process unit 

Source: The maintenance management system (equipment hierarchy) 

- Unit name 

- Unit class 

- Design capacity 

- Commissioning year 

asset 

### Equipment 

Source: The maintenance management system 

- Tag number 

- Serial number 

- Equipment class 

measure 

### Historian tag 

Source: The distributed control system and its historian 

- Tag id 

- Engineering unit 

- Scan rate 

event 

### Trip 

Source: The distributed control system and its historian 

- Timestamp 

- Tag 

- Cause code 

- belongs to → Restart 

- cited by → Restart plan 

event 

### Restart 

Source: The shift log 

- Gas restoration time 

- Stable production time 

- Suspension duration 

- Trips count 

- Leaks observed Drafted Confirmed by superintendent In progress Stable 

event 

### Thermal cycle 

Source: Derived from the distributed control system and its historian 

- Equipment 

- Start timestamp 

- End timestamp 

- stresses → Equipment 

record 

### Work order 

Source: The maintenance management system 

- Work order number 

- Equipment 

- Failure mode 

- concerns → Equipment 

record 

### Inspection finding 

Source: The inspection and corrosion monitoring records 

- Finding id 

- Equipment 

- Method Open Accepted Closed Brought forward 

- concerns → Equipment 

measure 

### Corrosion reading 

Source: The inspection and corrosion monitoring records 

- Point id 

- Thickness 

- Rate of loss 

measure 

### Vibration reading 

Source: The vibration monitoring system on the large compressors 

- Machine 

- Probe 

- Overall value 

- measures → Equipment 

record 

### Lab result 

Source: The laboratory system 

- Sample id 

- Parameter 

- Value 

document 

### Shift log entry 

Source: The shift log 

- Shift date 

- Author 

- Free text entry 

- narrates → Restart 

- supports → Restart plan 

record 

### Turnaround task 

Source: The turnaround planning system 

- Task id 

- Equipment 

- Scope line 

- concerns → Equipment 

document 

### Restart plan 

Source: The restart agent's draft, confirmed by the shift superintendent 

- Draft id 

- Matched restarts cited 

- Checks listed Drafted Confirmed Superseded 

- cites → Trip §02 Reference design 

## Steel Count Ledger 

Steel Count Ledger: Independently Counted Production for Every Steel Mill in Pakistan. 

14 objects · Pakistan · DOI 10.5281/zenodo.23126563 Read the full design 

site 

### Steel melting and re-rolling unit 

Source: Mill register 

- Mill registration number 

- Furnace count 

- Product types 

- District Onboarded Installation pending Live Suspended 

- hosts → Installation point 

asset 

### Installation point 

Source: The operator's central production record 

- Strand or cooling bed 

- Product type 

- Camera positions 

- IPC serial 

- Commissioning date Surveyed Installed Calibrated Operational Fault Tamper 

- runs on → Industrial PC 

asset 

### Industrial PC 

Source: The operator's central production record 

- Serial number 

- GPU model 

- NVMe capacity 

- Firmware version 

- UPS state Online Offline Degraded Tamper alert 

- emits → Production count event 

- → Daily uptime record 

- → Tamper or offline alert 

event 

### Production count event 

Source: The operator's central production record 

- Timestamp 

- Product type 

- Quantity 

- Line 

- Confidence 

- Dedup decision Counted Rejected as noise Reconciled Disputed 

- classifies as → Product type (Billets, Ingots, Rebars, Girders) 

material 

### Product type (Billets, Ingots, Rebars, Girders) 

Source: The operator's central production record 

- Section 

- Grade 

- Unit 

- Calibration profile 

- → Declared production 

record 

### Declared production 

Source: The mill's filings 

- Period 

- Quantity 

- Product type 

- Source system 

- Declared by Declared Under review Reconciled Discrepancy raised 

- opens against → Discrepancy case 

record 

### Discrepancy case 

Source: The operator's central production record 

- Mill 

- Period 

- Counted vs declared 

- Officer 

- Findings 

- Resolution Open Investigating Escalated Closed 

- assigned to → Revenue field officer 

actor 

### Revenue field officer 

Source: The authority's staff directory 

- Station 

- Assigned mills 

- Clearances 

- → Audit team 

actor 

### Audit team 

Source: The authority's staff directory 

- Team 

- Jurisdiction 

- Case load 

person 

### Steel mill staff 

Source: Mill register 

- Shift 

- Role 

- Training record 

event 

### Tamper or offline alert 

Source: The operator's central production record 

- Type 

- Camera or IPC 

- Timestamp 

- Cleared by Raised Acknowledged Cleared 

measure 

### Daily uptime record 

Source: The operator's central production record 

- Date 

- Ipc 

- Availability percent 

- Latency to dashboard 

record 

### Product calibration record 

Source: The operator's central production record 

- Product type 

- Installation point 

- Accuracy vs weighbridge 

- Model version Valid Expired In progress 

- validates → Production count event 

- measured against → Weighbridge record 

record 

### Weighbridge record 

Source: The mill's weighbridge 

- Batch 

- Tonnage 

- Timestamp 

- Mill §03 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. By design, steel and fertilizer records stay with the operator, in Pakistan. These are the sources the designs above read from. The maintenance management system (equipment hierarchy) The maintenance management system The distributed control system and its historian The shift log Derived from the distributed control system and its historian The inspection and corrosion monitoring records The vibration monitoring system on the large compressors The laboratory system The turnaround planning system The restart agent's draft, confirmed by the shift superintendent Mill register The operator's central production record The mill's filings The authority's staff directory The mill's weighbridge §04 Other industries 

## An ontology for every industry that runs Pakistan. Ontology for 

### Oil and Gas → Ontology for 

### Power and Utilities → Ontology for 

### Agriculture and Water → Ontology for 

### Mining → Ontology for 

### Automotive and Manufacturing → 

Start here 

## Build your steel and fertilizer ontology in house. 

Built with your engineers and owned by your institution. What it learns about steel and fertilizer stays with the operator, in Pakistan. Request a trial See Aineko work
