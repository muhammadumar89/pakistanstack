Canonical: https://pakistanstack.com/ontology/power-and-utilities/

Ontology for 

# Power and Utilities 

The network and the plant in one picture, from the grid station down to the meter. Request a trial See Aineko work 

Built from real operations in Pakistan 

Do not start from an empty page. Start from an ontology your industry already uses. 2 reference designs 25 objects modelled 24 typed links between them 9 sources of record read §01 Reference design 

## Distribution loss and theft reduction 

Sovereign AI Architecture for Distribution Loss and Theft Reduction in Pakistan. 

15 objects · Pakistan · DOI 10.5281/zenodo.24048559 Read the full design 

site 

### Grid station 

Source: The geographic information system of the network 

- Grid station code 

- Voltage level 

- Feeders supplied 

- Circle 

- Subdivision 

- supplies → Feeder 

asset 

### Feeder 

Source: The geographic information system of the network 

- Feeder ID 

- Voltage (11 kV or 33 kV) 

- carries → Transformer 

- metered by → Meter 

asset 

### Transformer 

Source: The energy audit records per feeder and transformer 

- Transformer number 

- Capacity kVA 

- Feeder 

- serves → Service connection 

asset 

### Service connection 

Source: The customer information and billing system 

- Reference number 

- Consumer category 

- Tariff 

- carries → Meter 

- billed under → Tariff 

asset 

### Meter 

Source: The meter data management system 

- Meter number 

- Meter multiplier 

- reports → Interval load 

- yields → Reading 

- raises → Tamper event 

measure 

### Interval load 

Source: The meter data management system 

- Timestamp 

- KWh per interval 

- Meter 

record 

### Reading 

Source: The customer information and billing system 

- Reading date 

- Units 

- Actual or estimated 

record 

### Billing account 

Source: The customer information and billing system 

- Account number 

- Billed units 

- Amount 

- priced by → Tariff 

record 

### Tariff 

Source: The customer information and billing system 

- Tariff code 

- Slab rates 

- Consumer category 

event 

### Inspection 

Source: The meter reading and inspection app 

- Inspection date 

- Team 

- Findings 

- visits → Meter 

event 

### Tamper event 

Source: The meter data management system 

- Event type 

- Meter 

- Timestamp 

- opens → Theft case 

record 

### Theft case 

Source: The theft case register 

- Case number 

- PPC section 

- Consumer category 

- yields → Recovery 

record 

### Recovery 

Source: The theft case register 

- Amount recovered 

- Case reference 

- Arrears route 

document 

### Agent draft 

- Draft type 

- Ranked causes 

- Evidence citations 

- Model version 

- Confidence Drafted Approved Amended Rejected Expired 

event 

### Approval 

- Approver role 

- Officer grade 

- Timestamp 

- Artifact hash 

- Written reason 

- settles → Agent draft §02 Reference design 

## Turbine Island Watch 

Turbine Island Watch: Condition Monitoring and Diagnostics for a Combined Cycle Plant in Pakistan. 

10 objects · Pakistan · DOI 10.5281/zenodo.23365092 Read the full design 

asset 

### Steam Turbine STG-1 

Source: The DCS 

- KKS tag 

- ISO 20816 Zone A/B vibration band per bearing 

- Operating hours since overhaul 

- HEI damage item status rehabilitated commissioning reliability test performance test operating trip 

asset 

### New Steam Turbine Generator (280 MW, 20 kV hydrogen-cooled) 

Source: The DCS 

- MCR rating 

- Hydrogen pressure 

- Rotor winding short-circuit detection status 

- Excitation system state installed pre-commissioning synchronised operating trip 

- driven by → Steam Turbine STG-1 

asset 

### 3500 Vibration Monitoring Rack 

Source: The DCS 

- Channel list 

- Probe health 

- Alarm setpoints rehabilitated calibrated online degraded 

- monitors bearings of → Steam Turbine STG-1 

- channel proven by → Instrument Calibration Record 

event 

### Condition Anomaly Alert 

Source: Hyper Ontology 

- Source channel and KKS tag 

- Trigger threshold or model 

- Severity (ISO 20816 zone) 

- Prescribed action 

- Acknowledgement timestamps raised acknowledged in review prescribed closed false positive 

- raised from the channel on → 3500 Vibration Monitoring Rack 

- on asset → Steam Turbine STG-1 

- closed by → Condition Work Order 

- closed out by → Commissioning and Performance Test Record 

record 

### Condition Work Order 

Source: Document Management System 

- Linked alert 

- Priority from the specification's list 

- Corrective measure 

- Closure evidence raised approved in progress completed verified 

- attached engineer → Warranty Engineer (Contractor, DLP) 

record 

### Instrument Calibration Record 

Source: Document Management System 

- Instrument KKS tag 

- Calibration date 

- Pass or fail result 

- Next due date due passed failed replaced 

record 

### Commissioning and Performance Test Record 

Source: Document Management System 

- Test type 

- AGPO against GGPO result 

- Trip root-cause findings 

- Approval status procedures submitted approved executed shortfall passed 

actor 

### Shift Operator (Employer's operational personnel) 

Source: The DCS 

- PTW authorisations held 

- Units under watch 

- Acknowledgement authority 

- acknowledges → Condition Anomaly Alert 

actor 

### Warranty Engineer (Contractor, DLP) 

Source: Document Management System 

- Assigned defects 

- Response due dates 

- Corrective actions owned 

measure 

### STG-1 Availability (RTR-derived) 

Source: The DCS 

- Hours at base load in 72-hour window 

- Trips during RTR 

- GGPO shortfall magnitude 

- derived for → Steam Turbine STG-1 §03 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. By design, power and utilities records stay with the operator, in Pakistan. These are the sources the designs above read from. The geographic information system of the network The energy audit records per feeder and transformer The customer information and billing system The meter data management system The meter reading and inspection app The theft case register The DCS Hyper Ontology Document Management System §04 Other industries 

## An ontology for every industry that runs Pakistan. Ontology for 

### Oil and Gas → Ontology for 

### Agriculture and Water → Ontology for 

### Mining → Ontology for 

### Steel and Fertilizer → Ontology for 

### Automotive and Manufacturing → 

Start here 

## Build your power and utilities ontology in house. 

Built with your engineers and owned by your institution. What it learns about power and utilities stays with the operator, in Pakistan. Request a trial See Aineko work
