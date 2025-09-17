# OT Discovery API - Demo Guide

## 🎯 **Purpose**
The OT Discovery API demonstrates how the system discovers and ingests new OT equipment to expand plant visibility. This shows the complete workflow from discovery to canonicalization.

## 🔍 **What the OT Discovery API Does**

### **Discovery Sources**
1. **Network Discovery**: Scans the network for OT devices
2. **File Upload**: Processes uploaded OT data files
3. **API Integration**: Connects to OT system APIs

### **Mock Discovery Data**
- **Furnace F-101B**: Network-discovered furnace with IP address and services
- **Compressor C-202**: Network-discovered compressor with OPC UA support
- **Column T-202**: File-uploaded distillation column specifications
- **ESD System**: Network-discovered safety system
- **Cooling Tower CT-301**: File-uploaded utility equipment

## 🚀 **Demo Workflow**

### **Step 1: Network Discovery**
1. **Click "Discover Devices"** - Simulates network scanning
2. **Observe Results** - Shows discovered devices with IP addresses, services, and status
3. **Note Details** - IP addresses, MAC addresses, vendor information, firmware versions

### **Step 2: Individual Equipment Discovery**
1. **Click "Discover Furnace F-101B"** - Shows specific furnace discovery
2. **Click "Discover Compressor C-202"** - Shows compressor discovery
3. **Click "Discover Column T-202"** - Shows file-uploaded column data
4. **Click "Discover ESD System"** - Shows safety system discovery
5. **Click "Discover Cooling Tower"** - Shows utility equipment discovery

### **Step 3: Bulk Discovery**
1. **Click "Discover All Missing Equipment"** - Discovers all missing equipment at once
2. **Review Results** - Shows comprehensive list of discovered items
3. **Note Coverage** - See how discovery improves plant visibility

### **Step 4: Ingestion into Canonicalizer**
1. **Click "Ingest into Canonicalizer"** - Feeds discovered data to canonicalizer
2. **Observe Results** - Shows ingestion statistics (published vs. pending)
3. **Check Canonical Items** - View the newly canonicalized equipment

## 📊 **Mock Data Details**

### **Network Discovery Data**
```json
{
  "device_id": "FURNACE_F101B",
  "device_name": "Furnace F-101B",
  "device_type": "FURNACE",
  "ip_address": "192.168.100.12",
  "vendor": "Foster Wheeler",
  "model": "FW-50000",
  "services": ["MODBUS_TCP", "HTTP", "SNMP"],
  "status": "ONLINE"
}
```

### **File Upload Data**
```json
{
  "file_name": "T202_Column_Data.xlsx",
  "equipment_data": {
    "tag": "T-202",
    "name": "Ethylene-Ethane Separation Column B",
    "type": "DISTILLATION_COLUMN",
    "diameter": "3.5 meter",
    "height": "45 meter",
    "trays": 60
  }
}
```

### **API Integration Data**
```json
{
  "system_name": "Honeywell Experion PKS",
  "discovered_loops": [
    {
      "loop_id": "TIC-101B",
      "loop_name": "Furnace F-101B Temperature Control",
      "controller_type": "PID"
    }
  ]
}
```

## 🎨 **UI Features**

### **Discovery Sources Section**
- **Network Discovery**: Blue button for network scanning
- **File Upload**: Green button for file upload simulation
- **API Integration**: Purple button for API connection simulation

### **Mock Discovery Buttons**
- **Individual Equipment**: Orange, blue, green, red, purple buttons
- **Bulk Discovery**: Gray button for discovering all missing equipment
- **Color Coding**: Each equipment type has its own color

### **Discovery Results**
- **Device Cards**: Show discovered equipment with details
- **Status Tags**: "DISCOVERED" tags for visual confirmation
- **Action Buttons**: "Ingest into Canonicalizer" and "View Details"

## 💡 **Key Demo Points**

### **Discovery Capabilities**
- **Network Scanning**: Automatically finds OT devices on the network
- **File Processing**: Handles uploaded OT data files
- **API Integration**: Connects to existing OT systems
- **Multiple Sources**: Combines data from different discovery methods

### **Data Quality**
- **Rich Metadata**: IP addresses, vendor info, firmware versions
- **Service Detection**: Identifies available protocols (MODBUS, OPC UA, etc.)
- **Status Monitoring**: Shows device online/offline status
- **Location Data**: Includes coordinates and functional locations

### **Integration Workflow**
- **Discovery → Ingestion → Canonicalization**
- **Seamless Integration**: Discovered data flows directly to canonicalizer
- **Quality Assurance**: Confidence scoring and SME review
- **Audit Trail**: All discoveries are logged and tracked

## 🔧 **Technical Implementation**

### **API Endpoints**
- **GET** `/canon/discovery-data` - Returns mock discovery data
- **POST** `/canon/discover-equipment` - Simulates equipment discovery
- **POST** `/canon/ingest-discovered` - Ingests discovered data into canonicalizer

### **Data Flow**
1. **Discovery**: Scan network, upload files, connect APIs
2. **Processing**: Parse and validate discovered data
3. **Ingestion**: Feed data to canonicalizer
4. **Canonicalization**: Generate canonical IDs and confidence scores
5. **Publishing**: Add to canonical graph or SME review queue

### **Mock Data Sources**
- **Network Discovery**: 3 devices (Furnace, Compressor, ESD)
- **File Upload**: 2 equipment items (Column, Cooling Tower)
- **API Integration**: 2 systems (Honeywell, SAP PM)

## 🎯 **Demo Success Criteria**

### **Audience Understanding**
- ✅ Understands how OT equipment is discovered
- ✅ Sees the integration with canonicalizer
- ✅ Recognizes the value of automated discovery
- ✅ Appreciates the data quality and metadata

### **Business Value**
- ✅ Demonstrates automated discovery capabilities
- ✅ Shows how to expand plant visibility
- ✅ Highlights the integration workflow
- ✅ Provides clear path from discovery to canonicalization

## 📈 **Demo Scenarios**

### **Scenario 1: New Equipment Discovery**
- "We just installed a new furnace - how do we add it?"
- Show network discovery finding the new device
- Demonstrate ingestion into canonicalizer

### **Scenario 2: Legacy System Integration**
- "We have old equipment not in our systems"
- Show file upload for legacy data
- Demonstrate how it gets canonicalized

### **Scenario 3: API Integration**
- "We want to connect to our existing DCS"
- Show API integration discovery
- Demonstrate real-time data ingestion

This OT Discovery API perfectly demonstrates how the system expands plant visibility through automated discovery and seamless integration with the canonicalizer!



