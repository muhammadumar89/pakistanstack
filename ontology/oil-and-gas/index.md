Canonical: https://pakistanstack.com/ontology/oil-and-gas/

Ontology for 

# Oil and Gas 

Safety, storage and pipelines on one model, from the incident register to the tank farm. Request a trial See Aineko work 

Built from real operations in Pakistan 

Do not start from an empty page. Start from an ontology your industry already uses. 3 reference designs 42 objects modelled 38 typed links between them 21 sources of record read §01 Reference design 

## Sovereign HSE Watch 

Sovereign HSE Watch: Predictive Risk and Early Warning on an HSE Control and Command Platform. 

12 objects · Pakistan · DOI 10.5281/zenodo.23119714 Read the full design 

asset 

### Operating Facility / Site 

- Facility name 

- Operating area 

- Area classification 

- Shift pattern 

- hosts → HSE Equipment 

- locates → HSE Incident 

- locates → Near Miss Report 

- locates → Inspection / Audit Record 

asset 

### HSE Equipment 

Source: SAP PM 

- Criticality 

- Running hours 

record 

### HSE Incident 

Source: SAP EHS 

- generates → Corrective Action 

record 

### Near Miss Report 

- Potential severity 

- Failed barrier 

record 

### Corrective Action 

Source: SAP 

- Owner 

- Closure evidence Open Closed Verified 

record 

### Inspection / Audit Record 

Source: SAP QM 

- raises → Corrective Action 

document 

### HSE Document 

- OCR status 

- evidences → HSE Incident 

event 

### Sensor Reading 

Source: SCADA historian 

- measured on → HSE Equipment 

- precedes → Anomaly Event 

event 

### Anomaly Event 

Source: Raised by a detection model 

- affects → HSE Equipment 

- triggers → Agent Recommendation 

event 

### Agent Recommendation 

Source: Raised by an agent 

- cites → HSE Document 

- names approver → HSE Person 

- becomes on approval → Corrective Action 

person 

### HSE Person 

Source: The operator's identity provider 

person 

### HSE Role 

Source: The operator's identity provider §02 Reference design 

## Tank gauging integrity for a fuel terminal 

Loop Integrity Watch: Ending Distorted Radar Level Readings and Tank-to-Tank Swapping Across the Tank Farm. 

15 objects · Pakistan · DOI 10.5281/zenodo.23157967 Read the full design 

asset 

### Fuel Tank 

Source: Centralized gauging software 

- Tank number (TK-xxx) 

- Section (gasoline or kerosene) 

- Loop assignment 

- Product stored 

- Capacity 

- Current level Reading Distorted Swapped Offline 

- records → Gauge Reading 

- raises on → Data Quality Event 

- projects → Central Inventory Picture 

asset 

### Radar Tank Gauge (RTG) 

Source: Centralized gauging software 

- Modbus slave address 

- Loop number 

- OEM 

- Last reading timestamp 

- Signal quality Healthy Degraded No response 

- measures → Fuel Tank 

- → RTG Communication Loop 

asset 

### RTG Communication Loop 

Source: Loop wiring records 

- Loop number (Loop01-03) 

- Tanks served 

- Booster count 

- Segment length 

- Terminating resistance Healthy Degraded Failed 

- arrives over → Gauge Reading 

- names → Data Quality Event 

- documented by → Loop Wiring As-Built 

asset 

### Modbus Booster (Repeater) 

Source: The service order 

- OEM 

- Serial number 

- Loops served 

- Supply voltage 24VDC 

- Commissioning date In warranty Out of warranty Failed 

- repeats → RTG Communication Loop 

asset 

### Explosion Proof Junction Box 

Source: Site hazardous-area register 

- Protection concept (Eex'n') 

- Location section 

- Contents (repeater, PSU, breakers, marshalling) 

- Certificate reference 

measure 

### Gauge Reading 

Source: Centralized gauging software 

- Timestamp 

- Level 

- Temperature 

- Quality flag 

- Source loop 

event 

### Data Quality Event 

Source: The integrity monitor 

- Tank 

- Event type (stuck value, swapped data, distortion) 

- Detected at 

- Cleared by 

- Loop affected Open Acknowledged Resolved 

- aggregates → Central Inventory Picture 

system 

### Central Inventory Picture 

Source: The system of context 

- Tanks covered 

- Data availability 

- Open quality events 

- Last sync 

document 

### Loop Wiring As-Built 

Source: Loop wiring records 

- Loop number 

- Cable schedule 

- Gland schedule 

- Signal levels recorded 

- Revision Draft Issued for construction As-built 

record 

### Service Order 

Source: The operator's procurement record 

- Public reference 

- Order number 

- Issue date 

- 90-day completion deadline 

- Invoice number Issued In progress Completed 

- authorizes → Modbus Booster (Repeater) 

record 

### Warranty and Support Record 

Source: The service order 

- Equipment covered 

- Start date 

- 12-month end date 

- Support tickets 

- Resolution times Expired 

- → Service Order 

document 

### OEM Authorization Letter 

Source: The OEM 

- Issued by the host's OEM 

- Service provider named 

- Scope of authorization 

- Validity 

- → Warranty and Support Record 

record 

### HSE Work Permit 

Source: The operator's HSE permit system 

- Permit type 

- Work location 

- Validity window 

- Isolation reference 

- Issuer Requested Issued Closed 

- governs → Explosion Proof Junction Box 

person 

### Instrumentation Technician 

Source: The service provider's roster 

- Name 

- Employer 

- Ex competence 

- Assigned loop 

- maintains → Modbus Booster (Repeater) 

person 

### Location Engineer 

Source: The operator's directory 

- Name 

- Section 

- Approval authority 

- Acceptance sign-off §03 Reference design 

## Corridor Guard for gas pipelines 

Corridor Guard: Validated DC Interference Assessment and Mitigation for Every Gas Pipeline Near the Electrode Station. 

15 objects · Pakistan · DOI 10.5281/zenodo.23308093 Read the full design 

asset 

### 8-inch Line 

- Diameter 8 inch 

- Insulating joint PFIJ Short at KP-0 

- Coating condition report 

- Buried up to 30 ft 

- insulating joint → Insulating Joints PFIJ 

asset 

### 10-inch Loop Line 

- Diameter 10 inch 

- Loop line tied in after commissioning 

- Insulating joint PFIJ OK at KP-0 

- Coating condition report 

- insulating joint → Insulating Joints PFIJ 

asset 

### Original Anode Bed 

- Installed 2000 

- High silicon cast iron anodes 

asset 

### TEG Unit 

- Installed 1972 

- Thermoelectric generator feeding cathodic protection 

- feeds → Cathodic Protection System 

asset 

### Anode 1 (MP-3.40) 

- Test point MP-3.40 

- Installed 2025 

- Serves the 10-inch loop line 

asset 

### Anode 2 (MP-6.97) 

- Test point MP-6.97 

- Installed 2025 

- Serves the 10-inch loop line 

asset 

### Insulating Joints PFIJ 

- 8-inch line KP-0 PFIJ Short 

- 10-inch line KP-0 PFIJ OK 

- Location along the line 

- As-found condition, subject to field verification 

asset 

### Electrode Station 

- Electrode element 75 mm diameter x 1200 mm length 

- High silicon iron rod material 

- Coke bed volume about six cubic meters 

- Backfill resistivity 0.02 ohm-meter 

- Bed length sixty meters 

system 

### HVDC Transmission System 

Source: The direct current system's configuration record, read only 

- Main transmission line ±500 kV 

- Electrode line 66 kV 

- Bipolar rating 1300 MW 

- Per-pole current 1300 A 

- Monopolar ground return up to 1.3 kA 

- DC fault current 5 to 7 kA Bipolar operation, no electrode current Monopolar return Converter blocked Backup protection interrupt 

- terminates at → Electrode Station 

- drives assessment → DC Interference Assessment 

asset 

### CP Test Point 

- MP designation 

- Coordinates 

- Pipe-to-soil DC potential reading, V vs CSE 

- Survey date 

- Crew 

- reads potential → DC Interference Assessment 

system 

### Cathodic Protection System 

- TEG-fed protected sections 

- Protective criterion -0.85 V vs CSE Protected Under-protected Interference detected 

document 

### Soil Investigation Report 

Source: The operator's data package, read only 

- Soil resistivity, layered and variable from region to region 

- Backfill and coke bed resistivity 

- Route sections 

- Survey dates 

- calibrates model → DC Interference Assessment 

document 

### Detail of Available Data for Assessment 

Source: The operator's data package, read only 

- Initial assessment report by the operator 

- Index of the furnished package 

- lists report → Soil Investigation Report 

record 

### DC Interference Assessment 

- Modelled pipe-to-soil potential shift 

- Safe-distance finding 

- Validation basis and its limits 

- Operating state modelled Modelled Calibrated Reviewed Accepted 

- motivates measure → Mitigation Measure 

record 

### Mitigation Measure 

- Measure type 

- BOQ item and quantity 

- Target pipeline and section Proposed Designed Priced in the bill of quantities Accepted §04 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. By design, oil and gas records stay with the operator, in Pakistan. These are the sources the designs above read from. SAP PM SAP EHS SAP SAP QM SCADA historian Raised by a detection model Raised by an agent The operator's identity provider Centralized gauging software Loop wiring records The service order Site hazardous-area register The integrity monitor The system of context The operator's procurement record The OEM The operator's HSE permit system The service provider's roster The operator's directory The direct current system's configuration record, read only The operator's data package, read only §05 Other industries 

## An ontology for every industry that runs Pakistan. Ontology for 

### Power and Utilities → Ontology for 

### Agriculture and Water → Ontology for 

### Mining → Ontology for 

### Steel and Fertilizer → Ontology for 

### Automotive and Manufacturing → 

Start here 

## Build your oil and gas ontology in house. 

Built with your engineers and owned by your institution. What it learns about oil and gas stays with the operator, in Pakistan. Request a trial See Aineko work
