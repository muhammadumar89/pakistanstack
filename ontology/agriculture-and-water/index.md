Canonical: https://pakistanstack.com/ontology/agriculture-and-water/

Ontology for 

# Agriculture and Water 

Canals and fields as living objects, from the barrage to the crop cycle. Request a trial See Aineko work 

Built from real operations in Pakistan 

Do not start from an empty page. Start from an ontology your industry already uses. 2 reference designs 28 objects modelled 25 typed links between them 15 sources of record read §01 Reference design 

## Canal irrigation water allocation 

A Self-Improving AI System for Canal Irrigation Water Allocation in Pakistan. 

16 objects · Pakistan · DOI 10.5281/zenodo.24048587 Read the full design 

asset 

### Barrage 

Source: Barrage and head regulator gauge records 

- River 

- Provincial share under the accord 

- Gauge readings 

- Head regulators commanded 

- commands → Head regulator 

asset 

### Head regulator 

Source: The telemetry system 

- Design discharge 

- Gate settings 

- Telemetry station 

- sets → Gate 

- reports → Telemetry reading 

asset 

### Reach 

Source: Gauge reader diaries 

- Length 

- Siltation state 

asset 

### Gate 

Source: Indent and release ledgers 

- Current setting 

- Last adjustment 

asset 

### Outlet 

Source: Rotation schedules per distributary 

- Entitlement share 

- Command area 

- Delivery record 

site 

### Main canal 

Source: Indent and release ledgers 

- Command area 

- Branches 

- Distributary count 

- branches to → Distributary 

site 

### Distributary 

Source: Rotation schedules per distributary 

- Command area 

- Rotation schedule 

- Minors 

- follows → Rotation 

event 

### Rotation 

Source: Rotation schedules per distributary 

- Period 

- Outlets served 

- Entitlement per outlet 

- entitles → Outlet 

event 

### Shortfall 

- Measured versus indent 

- Onset date 

- Likely cause 

- Confirmed by Open Cause drafted Cause confirmed Corrected 

- judged against → Indent 

event 

### Season 

- Kharif or rabi 

- Dates 

- Authority's share 

- opens → Crop area 

record 

### Indent 

Source: Indent and release ledgers 

- Ten day period 

- Canal 

- Requested discharge 

- draws on → Crop area 

record 

### Release 

Source: Indent and release ledgers 

- Released discharge 

- Date 

- Gate instruction 

- instructs → Gate 

- measured at → Head regulator 

record 

### Complaint 

Source: The complaint register 

- Complainant area 

- Date 

- Distributary 

- names → Distributary 

record 

### Crop area 

Source: The revenue crop records 

- Crop 

- Acreage 

- Season 

- covers → Distributary 

measure 

### Telemetry reading 

Source: The telemetry system 

- Flow depth 

- Velocity 

- Computed discharge 

measure 

### Gauge reading 

Source: Gauge reader diaries 

- Depth 

- Location 

- Reader §02 Reference design 

## Field Ledger farm data dashboard 

Field Ledger: An Open Source Agriculture Data Dashboard the Operator Fully Owns. 

12 objects · Pakistan · DOI 10.5281/zenodo.23186671 Read the full design 

site 

### Farm Site 

Source: The operator's farm register 

- Farm name 

- Location 

- Crops under cultivation 

- Number of sensors 

- Connectivity status Online Degraded Offline 

- contains → Field 

site 

### Field 

Source: The operator's farm register 

- Plot ID 

- Area 

- Soil type 

- Crop variety 

- Boundary geometry 

- carries → Crop Cycle 

- → Sensor Device 

event 

### Crop Cycle 

Source: The operator's farm records 

- Crop variety 

- Sowing date 

- Expected harvest date Planned Sown Growing Harvested 

asset 

### Sensor Device 

Source: The site sensor feeds 

- Device ID 

- Parameter measured 

- Location on farm 

- Health 

- produces → Sensor Reading 

measure 

### Sensor Reading 

Source: The site sensor feeds 

- Timestamp 

- Parameter 

- Value 

- Unit 

- Source device 

document 

### Historical Dataset 

Source: The big data and analytics repository (BDAR) 

- Dataset title 

- Source agency 

- Format 

- Coverage period 

- restricted by → Access Role 

document 

### Publication 

Source: The big data and analytics repository (BDAR) 

- Title 

- Authors 

- Year 

- relates to → Crop Cycle 

person 

### Dashboard User 

Source: The operator's directory 

- Name 

- Organisation 

- Assigned role 

record 

### Access Role 

Source: The dashboard's role-based access control 

- Role name 

- Permissions 

- Dashboard scope 

- governs → Dashboard User 

event 

### Alert 

Source: The dashboard 

- Alert type 

- Triggering threshold 

- Sensor or dataset 

- points to → Sensor Device 

- points to → Sensor Reading 

- acknowledged by → Dashboard User 

document 

### Report 

Source: The dashboard 

- Title 

- Reporting period 

- Format (CSV/Excel/PDF) 

- summarizes → Crop Cycle 

system 

### Data Source Connection 

Source: The adapter tier 

- Source system name 

- Protocol/interface 

- Refresh cadence 

- Last successful pull 

- feeds → Farm Site §03 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. By design, agriculture and water records stay with the operator, in Pakistan. These are the sources the designs above read from. Barrage and head regulator gauge records The telemetry system Gauge reader diaries Indent and release ledgers Rotation schedules per distributary The complaint register The revenue crop records The operator's farm register The operator's farm records The site sensor feeds The big data and analytics repository (BDAR) The operator's directory The dashboard's role-based access control The dashboard The adapter tier §04 Other industries 

## An ontology for every industry that runs Pakistan. Ontology for 

### Oil and Gas → Ontology for 

### Power and Utilities → Ontology for 

### Mining → Ontology for 

### Steel and Fertilizer → Ontology for 

### Automotive and Manufacturing → 

Start here 

## Build your agriculture and water ontology in house. 

Built with your engineers and owned by your institution. What it learns about agriculture and water stays with the operator, in Pakistan. Request a trial See Aineko work
