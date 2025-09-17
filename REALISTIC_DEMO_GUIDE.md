# Deloitte Chemical Plant - OT Performance Assurance Demo

## 🏭 Plant Overview
**Facility**: Deloitte Chemical Plant - Houston, TX  
**Type**: Ethylene Production Facility  
**Capacity**: 500,000 tons/year ethylene  
**Process**: Steam cracking of ethane to produce ethylene

### Plant Units
- **Unit 100 - Furnace Area**: 4 x 50MW cracking furnaces (F-101A/B/C/D)
- **Unit 200 - Separation Area**: 3-stage compression (C-201/202/203) + 6 distillation columns (T-201-T206)
- **Unit 300 - Utilities**: Boilers (B-301), pumps (P-301), cooling towers
- **Unit 400 - Storage**: Product storage tanks (T-401/402) and loading facilities

## 🔧 Control Systems
- **DCS**: Honeywell Experion PKS (Process Control)
- **SIS**: Triconex Safety Instrumented System
- **PLC**: Allen-Bradley ControlLogix (Utilities)
- **Historian**: OSIsoft PI System (Data Collection)
- **CMMS**: SAP PM (Maintenance Management)

## 📊 Data Sources & Raw Data

### 1. OSIsoft PI Historian
**File**: `backend/app/data/historian_raw_data.json`
**Content**: 8 process tags with realistic metadata
- **TT-001.PV**: Furnace F-101A Outlet Temperature (0-1000°C)
- **PT-002.PV**: Furnace F-101A Outlet Pressure (0-300 kPa)
- **FT-003.PV**: Furnace F-101A Feed Flow (0-60,000 kg/h)
- **PT-101.PV**: Compressor C-201 Suction Pressure (0-600 kPa)
- **TT-102.PV**: Compressor C-201 Discharge Temperature (0-250°C)
- **LT-201.PV**: Column T-201 Level (0-100%)
- **PT-301.PV**: Boiler B-301 Steam Pressure (0-2500 kPa)
- **LT-401.PV**: Storage Tank T-401 Level (0-100%)

**Realistic Features**:
- Hierarchical tag paths (`\\PLANT_A\\UNIT_100\\FURNACE\\F101A\\TT_001.PV`)
- Engineering units, scan rates, alarm limits
- Range values, typical values, compression settings
- Loop sheet references, instrument tags

### 2. Allen-Bradley ControlLogix PLC
**File**: `backend/app/data/plc_raw_data.json`
**Content**: 3 I/O modules with 11 I/O points
- **DI Module**: Fire alarms, water level alarms, pump status
- **DO Module**: Fuel valve commands, pump start/stop, fan control
- **AI Module**: Temperature, pressure, flow raw values

**Realistic Features**:
- L5X export format with rack/slot addressing
- Physical wiring information (terminal blocks, wire numbers, cables)
- Scaling parameters for analog inputs
- Module specifications and descriptions

### 3. AutoCAD P&ID
**File**: `backend/app/data/pandid_raw_data.json`
**Content**: 6 major process objects
- **F-101A**: Ethylene Cracking Furnace
- **P-101A**: Ethane Feed Line (12" carbon steel)
- **FV-101A**: Feed Control Valve (12" globe, 150#)
- **C-201**: Cracked Gas Compressor (centrifugal, 45,000 kg/h)
- **T-201**: Ethylene-Ethane Separation Column (3.5m dia, 60 trays)
- **P-301**: Cooling Water Pump (8x6x14, 5000 kg/h)

**Realistic Features**:
- Drawing metadata (revision, scale, sheet size)
- Material specifications, pressure ratings, dimensions
- Process connections and flow directions
- Manufacturer information and serial numbers

### 4. SAP PM CMMS
**File**: `backend/app/data/cmm_raw_data.json`
**Content**: 5 critical assets with maintenance history
- **ASSET-001**: Temperature Transmitter (Rosemount 3144P)
- **ASSET-002**: Pressure Transmitter (Rosemount 3051S)
- **ASSET-003**: Compressor C-201 (Elliott E-45)
- **ASSET-004**: Control Valve FV-101A (Fisher GLOBE_12_150)
- **ASSET-005**: Pump P-301 (Goulds 3196)

**Realistic Features**:
- Functional location hierarchy
- Maintenance schedules and history
- Spare parts inventory
- Warranty information, criticality ratings
- Technical specifications and coordinates

### 5. Honeywell Experion PKS DCS
**File**: `backend/app/data/dcs_raw_data.json`
**Content**: 5 control loops with PID parameters
- **TIC-101A**: Furnace Temperature Control (Kp=2.5, Ti=120, Td=30)
- **PIC-102A**: Furnace Pressure Control (Kp=1.8, Ti=60, Td=15)
- **FIC-103A**: Feed Flow Control (Kp=1.2, Ti=30, Td=5)
- **PIC-201**: Compressor Suction Pressure Control (Kp=2.0, Ti=90, Td=20)
- **TIC-202**: Compressor Discharge Temperature Control (Kp=1.5, Ti=60, Td=10)

**Realistic Features**:
- Complete loop configuration with PV/SP/OP tags
- PID tuning parameters and alarm limits
- Safety interlocks and disturbance variables
- Operator displays and trend references

## 🎯 Demo Workflow

### Step 1: Start the System
```bash
# Terminal 1 - Backend
cd "C:\Users\torhall\OneDrive - Deloitte (O365D)\documents\performance assurance\ot-performance-assurance"
py -3.11 -m uvicorn backend.app.main:app --reload --port 8000

# Terminal 2 - Frontend
# Open simple-frontend.html in browser
```

### Step 2: Test Individual Sources
1. **Click "Historian Data"** - See 8 process tags with engineering units
2. **Click "PLC Data"** - See 11 I/O points with wiring information
3. **Click "P&ID Data"** - See 6 process objects with specifications
4. **Click "CMMS Data"** - See 5 assets with maintenance history
5. **Click "DCS Data"** - See 5 control loops with PID parameters

### Step 3: Multi-Source Canonicalization
1. **Click "Load All Sources & Canonicalize"**
2. **Observe Results**:
   - Total items processed from all sources
   - Source breakdown (items per source)
   - Confidence scores and publish status
   - Canonical IDs in format: `CANON::PLANT_A::UNIT_100::FURNACE::TEMPERATURE_SENSOR::A1B2C3`

### Step 4: Review Canonical Graph
1. **Click "View Canonical Items"** - See published high-confidence items
2. **Click "View Pending Review"** - See items requiring SME review
3. **Click "Publish"** - Move items from pending to canonical

### Step 5: Audit Trail
1. **Add Ledger Entry** - Document changes or approvals
2. **View Ledger Blocks** - See SHA-256 chained audit trail

## 🔍 Key Demo Points

### Realistic Data Complexity
- **Hierarchical naming** (\\PLANT_A\\UNIT_100\\FURNACE\\F101A\\TT_001.PV)
- **Engineering specifications** (materials, pressures, temperatures)
- **Maintenance data** (schedules, history, spare parts)
- **Control parameters** (PID tuning, alarm limits)
- **Physical information** (wiring, coordinates, connections)

### Canonicalization Intelligence
- **Entity resolution** across different naming conventions
- **Confidence scoring** based on data completeness
- **Unit mapping** from functional locations
- **Asset type classification** from various indicators
- **Metadata preservation** from all sources

### Business Value
- **Unified asset view** across all systems
- **Data quality assurance** with confidence scoring
- **Audit compliance** with immutable ledger
- **Operational efficiency** through automated resolution

## 🎨 UI Features

### Plant Overview
- Visual representation of 4 plant units
- Color-coded by function (Furnace, Separation, Utilities, Storage)
- Equipment tags and descriptions

### Multi-Source Integration
- Individual source buttons for testing
- "Load All Sources" for complete canonicalization
- Source breakdown statistics
- Detailed item display with metadata

### Canonical Graph Management
- Published vs. pending items
- Confidence score visualization
- SME review workflow
- Canonical ID display

### Audit Trail
- Immutable SHA-256 chained ledger
- Timestamp and payload tracking
- Evidence pack generation capability

## 🚀 Next Steps

This realistic demo demonstrates how Deloitte's OT Performance Assurance methodology works with real industrial data. The system shows:

1. **Data Integration**: How disparate systems are unified
2. **Entity Resolution**: How assets are matched across sources
3. **Quality Assurance**: How confidence scoring identifies gaps
4. **Audit Compliance**: How changes are tracked and verified
5. **Operational Value**: How unified data improves decision-making

The demo is ready for client presentations and showcases the practical application of OT Performance Assurance in a realistic chemical plant environment.



