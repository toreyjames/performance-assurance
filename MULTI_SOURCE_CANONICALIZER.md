# Multi-Source OT Data Canonicalizer

## Overview
The OT Performance Assurance system includes a sophisticated canonicalizer that can process data from multiple industrial sources and create a unified "canonical graph" of assets. This document explains how different data sources are integrated and canonicalized.

## Supported Data Sources

### 1. OSIsoft PI Historian
**Purpose**: Process historian tag metadata and trend data
**Data Format**: Tag configuration with engineering units, scan rates, and descriptions
**Canonicalization**:
- Extracts tag names, descriptions, and locations
- Maps to canonical format: `CANON::SITE::UNIT::SYSTEM::TYPE::CODE`
- Preserves metadata: data types, units, scan rates

**Example Input**:
```json
{
  "tag_name": "TT-001.PV",
  "description": "Temperature Process Value",
  "unit": "°C",
  "data_type": "FLOAT32",
  "scan_rate": 1000,
  "location": "Reactor 1 - Top"
}
```

**Canonical Output**:
```json
{
  "canonical_id": "CANON::PLANT_A::REACTOR_1::PROCESS_CONTROL::SENSOR::A1B2C3",
  "name": "Temperature Process Value",
  "tag": "TT-001.PV",
  "type": "Sensor",
  "confidence": 0.95
}
```

### 2. PLC Data (Siemens TIA Portal / Allen-Bradley Studio 5000)
**Purpose**: PLC project exports with I/O configuration
**Data Format**: I/O addresses, symbols, comments, and module information
**Canonicalization**:
- Maps I/O addresses to logical names
- Extracts comments and symbols
- Categorizes as Digital Input/Output based on address

**Example Input**:
```json
{
  "address": "I0.0",
  "symbol": "TT_001_ALARM",
  "data_type": "BOOL",
  "comment": "Temperature sensor alarm",
  "module": "DI_16",
  "rack": 0,
  "slot": 1
}
```

### 3. P&ID Data (AutoCAD P&ID / SmartPlant P&ID)
**Purpose**: Process and Instrumentation Diagrams
**Data Format**: Process objects with materials, sizes, and connections
**Canonicalization**:
- Maps P&ID objects to equipment types
- Extracts material and sizing information
- Links to process flow relationships

**Example Input**:
```json
{
  "object_id": "VALVE-001",
  "object_type": "VALVE",
  "tag": "PCV-002",
  "description": "Pressure control valve",
  "valve_type": "GLOBE",
  "size": "4 inch",
  "material": "Stainless Steel"
}
```

### 4. CMMS Data (SAP PM / Maximo)
**Purpose**: Computerized Maintenance Management System
**Data Format**: Asset records with maintenance history and specifications
**Canonicalization**:
- Maps asset IDs to equipment
- Extracts manufacturer and model information
- Links maintenance schedules and status

**Example Input**:
```json
{
  "asset_id": "ASSET-001",
  "asset_name": "Temperature Sensor TT-001",
  "manufacturer": "Rosemount",
  "model": "3144P",
  "serial_number": "RM001234",
  "installation_date": "2020-03-15",
  "status": "ACTIVE"
}
```

### 5. DCS Data (Honeywell Experion / Emerson DeltaV)
**Purpose**: Distributed Control System configuration
**Data Format**: Control loops with PID parameters and alarm limits
**Canonicalization**:
- Maps control loops to process variables
- Extracts tuning parameters
- Links setpoints and outputs

**Example Input**:
```json
{
  "loop_id": "TIC-001",
  "loop_name": "Reactor Temperature Control",
  "pv_tag": "TT-001.PV",
  "sp_tag": "TIC-001.SP",
  "op_tag": "PCV-002.OP",
  "controller": "PID",
  "tuning_params": {"kp": 2.5, "ti": 120, "td": 30}
}
```

## Canonicalization Process

### 1. Data Ingestion
- Each source type has a dedicated parser function
- Raw data is normalized to a common schema
- Source metadata is preserved for traceability

### 2. Entity Resolution
- Items are matched across sources using fuzzy matching
- Confidence scoring based on data completeness
- Duplicate detection and merging

### 3. Canonical ID Generation
**Format**: `CANON::SITE::UNIT::SYSTEM::TYPE::CODE`
- **SITE**: Plant or facility identifier
- **UNIT**: Process unit or area
- **SYSTEM**: Control system or discipline
- **TYPE**: Asset type (Sensor, Valve, Controller, etc.)
- **CODE**: Deterministic hash based on name/tag

### 4. Confidence Scoring
**Factors**:
- Required fields present (name, tag, site, unit): 0.7 points
- Additional metadata (description, location): 0.1 points
- Data quality indicators: 0.2 points
- **Threshold**: ≥80% confidence auto-publishes, <80% requires SME review

### 5. Publish Gate
- High-confidence items (≥80%) automatically published to canonical graph
- Low-confidence items queued for Subject Matter Expert review
- SME can approve, reject, or modify items before publishing

## API Endpoints

### Multi-Source Canonicalization
```http
POST /canon/resolve-multi-source
Content-Type: application/json

{
  "historian_data": { ... },
  "plc_data": { ... },
  "pandid_data": { ... },
  "cmm_data": { ... },
  "dcs_data": { ... }
}
```

### Individual Source Loading
```http
GET /canon/sample-data-sources
```
Returns sample data for all supported source types.

### Canonical Items Management
```http
GET /canon/items
POST /canon/publish
```

## Benefits

### 1. Unified Asset View
- Single source of truth for all OT assets
- Cross-system relationships and dependencies
- Consistent naming and identification

### 2. Data Quality Assurance
- Confidence scoring identifies data gaps
- SME review process ensures accuracy
- Audit trail for all changes

### 3. Regulatory Compliance
- Immutable audit ledger
- Evidence packs for regulatory review
- Traceability from source to canonical

### 4. Operational Efficiency
- Reduced manual data reconciliation
- Automated entity resolution
- Real-time asset visibility

## Implementation Notes

### Extensibility
- New source types can be added by implementing parser functions
- Confidence scoring algorithms can be customized
- Canonical ID format is configurable

### Performance
- In-memory storage for demo (production would use database)
- Batch processing for large datasets
- Incremental updates supported

### Security
- Source data provenance tracking
- Access audit logging
- Tamper-evident ledger

## Demo Workflow

1. **Load Individual Sources**: Test each data source type separately
2. **Load All Sources**: Process all sources simultaneously
3. **Review Results**: See confidence scores and source breakdown
4. **SME Review**: Approve pending items
5. **Audit Trail**: View canonical graph and ledger

This multi-source canonicalizer provides the foundation for the OT Performance Assurance system, enabling organizations to create a comprehensive, audit-ready map of their operational technology environment.

