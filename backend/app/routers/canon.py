from fastapi import APIRouter
import hashlib
import re
from typing import List, Dict, Any

router = APIRouter()

# In-memory storage for demo
canonical_items = []
pending_review = []

def generate_canonical_id(item: Dict[str, Any]) -> str:
    """Generate canonical ID: CANON::SITE::UNIT::SYSTEM::TYPE::CODE"""
    site = item.get('site', 'UNKNOWN').upper()
    unit = item.get('unit', 'UNKNOWN').upper()
    system = item.get('system', 'UNKNOWN').upper()
    asset_type = item.get('type', 'UNKNOWN').upper()
    
    # Generate deterministic code from name/tag
    name = item.get('name', item.get('tag', 'UNKNOWN'))
    code = hashlib.md5(name.encode()).hexdigest()[:6].upper()
    
    return f"CANON::{site}::{unit}::{system}::{asset_type}::{code}"

def calculate_confidence(item: Dict[str, Any]) -> float:
    """Calculate confidence score based on data quality"""
    score = 0.0
    
    # Base score for having required fields
    if item.get('name'): score += 0.3
    if item.get('tag'): score += 0.2
    if item.get('site'): score += 0.2
    if item.get('unit'): score += 0.1
    if item.get('system'): score += 0.1
    if item.get('type'): score += 0.1
    
    # Bonus for having additional metadata
    if item.get('description'): score += 0.05
    if item.get('location'): score += 0.05
    
    return min(score, 1.0)

@router.post("/resolve")
async def resolve(items: List[Dict[str, Any]]):
    """Resolve items to canonical IDs with confidence scoring"""
    resolved_items = []
    
    for item in items:
        canonical_id = generate_canonical_id(item)
        confidence = calculate_confidence(item)
        
        resolved_item = {
            **item,
            "canonical_id": canonical_id,
            "confidence": confidence,
            "status": "published" if confidence >= 0.8 else "pending_review"
        }
        
        if confidence >= 0.8:
            canonical_items.append(resolved_item)
        else:
            pending_review.append(resolved_item)
            
        resolved_items.append(resolved_item)
    
    return {
        "count": len(resolved_items),
        "items": resolved_items,
        "published": len([i for i in resolved_items if i["confidence"] >= 0.8]),
        "pending_review": len([i for i in resolved_items if i["confidence"] < 0.8])
    }

@router.get("/items")
async def list_items():
    """List all canonical items"""
    return {
        "canonical_items": canonical_items,
        "pending_review": pending_review,
        "total_canonical": len(canonical_items),
        "total_pending": len(pending_review)
    }

@router.post("/publish")
async def publish_items(item_ids: List[str]):
    """Publish items from pending review to canonical"""
    published = []
    
    for item_id in item_ids:
        # Find item in pending review
        for i, item in enumerate(pending_review):
            if item.get('canonical_id') == item_id:
                item['status'] = 'published'
                canonical_items.append(item)
                pending_review.pop(i)
                published.append(item)
                break
    
    return {
        "published": len(published),
        "items": published,
        "remaining_pending": len(pending_review)
    }

@router.get("/sample-data")
async def get_sample_data():
    """Return sample OT asset data for testing"""
    sample_data = [
        {
            "name": "Temperature Sensor 1",
            "tag": "TT-001",
            "site": "Plant A",
            "unit": "Reactor 1",
            "system": "Process Control",
            "type": "Sensor",
            "description": "Temperature sensor for reactor monitoring",
            "location": "Reactor 1 - Top"
        },
        {
            "name": "Pressure Control Valve",
            "tag": "PCV-002",
            "site": "Plant A", 
            "unit": "Reactor 1",
            "system": "Process Control",
            "type": "Valve",
            "description": "Pressure control valve for reactor pressure",
            "location": "Reactor 1 - Inlet"
        },
        {
            "name": "Flow Transmitter",
            "tag": "FT-003",
            "site": "Plant A",
            "unit": "Reactor 2", 
            "system": "Process Control",
            "type": "Sensor",
            "description": "Flow measurement transmitter",
            "location": "Reactor 2 - Outlet"
        },
        {
            "name": "Motor Control Center",
            "tag": "MCC-001",
            "site": "Plant A",
            "unit": "Utilities",
            "system": "Electrical",
            "type": "Controller",
            "description": "Motor control center for pumps",
            "location": "Electrical Room"
        }
    ]
    
    return {"sample_data": sample_data}

@router.get("/sample-data-sources")
async def get_sample_data_sources():
    """Return sample data from different OT sources"""
    import json
    import os
    
    # Load realistic raw data files
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    
    try:
        with open(os.path.join(data_dir, "historian_raw_data.json"), "r") as f:
            historian_data = json.load(f)
    except:
        historian_data = {"source": "OSIsoft PI Historian", "tags": []}
    
    try:
        with open(os.path.join(data_dir, "plc_raw_data.json"), "r") as f:
            plc_data = json.load(f)
    except:
        plc_data = {"source": "Allen-Bradley ControlLogix", "io_modules": []}
    
    try:
        with open(os.path.join(data_dir, "pandid_raw_data.json"), "r") as f:
            pandid_data = json.load(f)
    except:
        pandid_data = {"source": "AutoCAD P&ID", "objects": []}
    
    try:
        with open(os.path.join(data_dir, "cmm_raw_data.json"), "r") as f:
            cmm_data = json.load(f)
    except:
        cmm_data = {"source": "SAP PM CMMS", "assets": []}
    
    try:
        with open(os.path.join(data_dir, "dcs_raw_data.json"), "r") as f:
            dcs_data = json.load(f)
    except:
        dcs_data = {"source": "Honeywell Experion PKS", "control_loops": []}
    
    return {
        "historian_data": historian_data,
        "plc_data": plc_data,
        "pandid_data": pandid_data,
        "cmm_data": cmm_data,
        "dcs_data": dcs_data
    }

@router.get("/plant-visibility")
async def get_plant_visibility():
    """Return plant visibility analysis showing mapped vs missing equipment"""
    import json
    import os
    
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    
    try:
        with open(os.path.join(data_dir, "plant_visibility_data.json"), "r") as f:
            visibility_data = json.load(f)
        return visibility_data
    except Exception as e:
        return {"error": f"Could not load plant visibility data: {str(e)}"}

@router.get("/discovery-data")
async def get_discovery_data():
    """Return mock OT discovery data"""
    import json
    import os
    
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    
    try:
        with open(os.path.join(data_dir, "discovery_mock_data.json"), "r") as f:
            discovery_data = json.load(f)
        return discovery_data
    except Exception as e:
        return {"error": f"Could not load discovery data: {str(e)}"}

@router.post("/discover-equipment")
async def discover_equipment(equipment_type: str):
    """Simulate discovering specific equipment"""
    import json
    import os
    import time
    
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    
    try:
        with open(os.path.join(data_dir, "discovery_mock_data.json"), "r") as f:
            discovery_data = json.load(f)
        
        # Simulate discovery based on equipment type
        discovered_items = []
        
        if equipment_type == "furnace":
            discovered_items = discovery_data["discovery_sources"]["network_discovery"]["discovered_devices"][:1]  # F-101B
        elif equipment_type == "compressor":
            discovered_items = discovery_data["discovery_sources"]["network_discovery"]["discovered_devices"][1:2]  # C-202
        elif equipment_type == "column":
            discovered_items = [discovery_data["discovery_sources"]["file_upload"]["uploaded_files"][0]["equipment_data"]]  # T-202
        elif equipment_type == "safety":
            discovered_items = discovery_data["discovery_sources"]["network_discovery"]["discovered_devices"][2:3]  # ESD
        elif equipment_type == "utility":
            discovered_items = [discovery_data["discovery_sources"]["file_upload"]["uploaded_files"][1]["equipment_data"]]  # CT-301
        elif equipment_type == "all":
            # Return all discovered items
            discovered_items = []
            discovered_items.extend(discovery_data["discovery_sources"]["network_discovery"]["discovered_devices"])
            discovered_items.extend([f["equipment_data"] for f in discovery_data["discovery_sources"]["file_upload"]["uploaded_files"]])
            discovered_items.extend(discovery_data["discovery_sources"]["api_integration"]["connected_systems"][0]["discovered_loops"])
            discovered_items.extend(discovery_data["discovery_sources"]["api_integration"]["connected_systems"][1]["discovered_assets"])
        
        return {
            "equipment_type": equipment_type,
            "discovered_count": len(discovered_items),
            "discovered_items": discovered_items,
            "discovery_timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "status": "SUCCESS"
        }
    except Exception as e:
        return {"error": f"Could not discover equipment: {str(e)}"}

@router.post("/ingest-discovered")
async def ingest_discovered(discovered_items: List[Dict[str, Any]]):
    """Ingest discovered equipment into the canonicalizer"""
    resolved_items = []
    
    for item in discovered_items:
        # Convert discovered item to canonical format
        canonical_id = generate_canonical_id(item)
        confidence = calculate_confidence(item)
        
        resolved_item = {
            **item,
            "canonical_id": canonical_id,
            "confidence": confidence,
            "status": "published" if confidence >= 0.8 else "pending_review",
            "source_type": "discovery",
            "source_metadata": "OT Discovery API"
        }
        
        if confidence >= 0.8:
            canonical_items.append(resolved_item)
        else:
            pending_review.append(resolved_item)
            
        resolved_items.append(resolved_item)
    
    return {
        "ingested_count": len(resolved_items),
        "items": resolved_items,
        "published": len([i for i in resolved_items if i["confidence"] >= 0.8]),
        "pending_review": len([i for i in resolved_items if i["confidence"] < 0.8])
    }

@router.get("/plant-mapping")
async def get_plant_mapping():
    """Generate plant mapping data for 4D visualization"""
    import json
    import os
    
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    
    try:
        # Load plant mapping data
        with open(os.path.join(data_dir, "plant_visibility_data.json"), "r") as f:
            mapping_data = json.load(f)
        
        # Add current canonical items count
        mapping_data["canonical_items_count"] = len(canonical_items)
        mapping_data["pending_items_count"] = len(pending_review)
        
        return mapping_data
    except Exception as e:
        # Return mock data if file doesn't exist
        return {
            "plant_name": "Deloitte Chemical Plant - Houston",
            "units": [
                {
                    "unit_id": "100",
                    "name": "Furnace Unit",
                    "equipment": ["F-101A", "F-101B", "F-101C", "F-101D"],
                    "status": "operational",
                    "mapped_equipment": 4,
                    "total_equipment": 4
                },
                {
                    "unit_id": "200", 
                    "name": "Separation Unit",
                    "equipment": ["C-201", "T-201", "T-202", "T-203", "T-204", "T-205", "T-206"],
                    "status": "operational",
                    "mapped_equipment": 7,
                    "total_equipment": 7
                },
                {
                    "unit_id": "300",
                    "name": "Utilities Unit", 
                    "equipment": ["B-301", "P-301", "CT-301"],
                    "status": "operational",
                    "mapped_equipment": 3,
                    "total_equipment": 3
                },
                {
                    "unit_id": "400",
                    "name": "Storage Unit",
                    "equipment": ["T-401", "T-402"],
                    "status": "operational", 
                    "mapped_equipment": 2,
                    "total_equipment": 2
                }
            ],
            "process_flows": [
                {
                    "flow_id": "PF-001",
                    "name": "Ethylene Production",
                    "path": ["Feed → F-101A → C-201 → T-201 → T-202 → Product"],
                    "criticality": "high"
                },
                {
                    "flow_id": "PF-002", 
                    "name": "Safety Shutdown",
                    "path": ["ESD-001 → F-101A/B/C/D → Emergency Shutdown"],
                    "criticality": "critical"
                }
            ],
            "crown_jewel_paths": [
                {
                    "path_id": "CJ-001",
                    "name": "Primary Production Path",
                    "equipment": ["F-101A", "C-201", "T-201", "T-202"],
                    "business_impact": "high",
                    "dependencies": ["CT-301", "B-301"]
                },
                {
                    "path_id": "CJ-002",
                    "name": "Safety Systems",
                    "equipment": ["ESD-001", "F-101A", "F-101B", "F-101C", "F-101D"],
                    "business_impact": "critical",
                    "dependencies": []
                }
            ],
            "canonical_items_count": len(canonical_items),
            "pending_items_count": len(pending_review)
        }

@router.post("/resolve-multi-source")
async def resolve_multi_source(data_sources: Dict[str, Any]):
    """Resolve assets from multiple OT data sources"""
    resolved_items = []
    source_stats = {}
    
    for source_type, source_data in data_sources.items():
        source_items = []
        
        if source_type == "historian_data":
            source_items = parse_historian_data(source_data)
        elif source_type == "plc_data":
            source_items = parse_plc_data(source_data)
        elif source_type == "pandid_data":
            source_items = parse_pandid_data(source_data)
        elif source_type == "cmm_data":
            source_items = parse_cmm_data(source_data)
        elif source_type == "dcs_data":
            source_items = parse_dcs_data(source_data)
        
        # Resolve each item to canonical form
        for item in source_items:
            canonical_id = generate_canonical_id(item)
            confidence = calculate_confidence(item)
            
            resolved_item = {
                **item,
                "canonical_id": canonical_id,
                "confidence": confidence,
                "status": "published" if confidence >= 0.8 else "pending_review",
                "source_type": source_type,
                "source_metadata": source_data.get("source", "Unknown")
            }
            
            if confidence >= 0.8:
                canonical_items.append(resolved_item)
            else:
                pending_review.append(resolved_item)
                
            resolved_items.append(resolved_item)
        
        source_stats[source_type] = {
            "items_processed": len(source_items),
            "published": len([i for i in resolved_items if i["source_type"] == source_type and i["confidence"] >= 0.8]),
            "pending": len([i for i in resolved_items if i["source_type"] == source_type and i["confidence"] < 0.8])
        }
    
    return {
        "total_items": len(resolved_items),
        "source_breakdown": source_stats,
        "items": resolved_items,
        "published": len([i for i in resolved_items if i["confidence"] >= 0.8]),
        "pending_review": len([i for i in resolved_items if i["confidence"] < 0.8])
    }

def parse_historian_data(historian_data):
    """Parse historian tag metadata into canonical format"""
    items = []
    for tag in historian_data.get("tags", []):
        # Extract site and unit from tag path
        tag_path = tag.get("tag_name", "")
        if "\\PLANT_A\\" in tag_path:
            site = "PLANT_A"
            if "\\UNIT_100\\" in tag_path:
                unit = "UNIT_100"
                system = "FURNACE"
            elif "\\UNIT_200\\" in tag_path:
                unit = "UNIT_200"
                system = "COMPRESSOR" if "COMPRESSOR" in tag_path else "DISTILLATION"
            elif "\\UNIT_300\\" in tag_path:
                unit = "UNIT_300"
                system = "UTILITIES"
            elif "\\UNIT_400\\" in tag_path:
                unit = "UNIT_400"
                system = "STORAGE"
            else:
                unit = "UNKNOWN"
                system = "PROCESS_CONTROL"
        else:
            site = "PLANT_A"
            unit = "UNKNOWN"
            system = "PROCESS_CONTROL"
        
        # Determine asset type from tag name
        tag_name = tag.get("tag_name", "")
        if "TT" in tag_name:
            asset_type = "TEMPERATURE_SENSOR"
        elif "PT" in tag_name:
            asset_type = "PRESSURE_SENSOR"
        elif "FT" in tag_name:
            asset_type = "FLOW_SENSOR"
        elif "LT" in tag_name:
            asset_type = "LEVEL_SENSOR"
        else:
            asset_type = "INSTRUMENT"
        
        item = {
            "name": tag.get("description", tag.get("tag_name", "Unknown")),
            "tag": tag.get("tag_name", ""),
            "site": site,
            "unit": unit,
            "system": system,
            "type": asset_type,
            "description": tag.get("description", ""),
            "location": tag.get("location", ""),
            "metadata": {
                "data_type": tag.get("data_type"),
                "unit": tag.get("unit"),
                "scan_rate": tag.get("scan_rate"),
                "engineering_units": tag.get("engineering_units"),
                "alarm_high": tag.get("alarm_high"),
                "alarm_low": tag.get("alarm_low"),
                "range_min": tag.get("range_min"),
                "range_max": tag.get("range_max"),
                "typical_value": tag.get("typical_value"),
                "instrument_tag": tag.get("instrument_tag"),
                "loop_sheet": tag.get("loop_sheet")
            }
        }
        items.append(item)
    return items

def parse_plc_data(plc_data):
    """Parse PLC I/O configuration into canonical format"""
    items = []
    for module in plc_data.get("io_modules", []):
        for io in module.get("io_points", []):
            # Determine system from module description
            module_desc = module.get("description", "")
            if "Unit 300" in module_desc:
                unit = "UNIT_300"
                system = "UTILITIES"
            elif "Unit 100" in module_desc:
                unit = "UNIT_100"
                system = "FURNACE"
            elif "Unit 200" in module_desc:
                unit = "UNIT_200"
                system = "COMPRESSOR"
            else:
                unit = "UNKNOWN"
                system = "PLC_CONTROL"
            
            # Determine asset type from symbol
            symbol = io.get("symbol", "")
            if "ALARM" in symbol:
                asset_type = "ALARM_POINT"
            elif "RUNNING" in symbol:
                asset_type = "STATUS_POINT"
            elif "START" in symbol or "STOP" in symbol:
                asset_type = "CONTROL_POINT"
            elif "RAW" in symbol:
                asset_type = "ANALOG_INPUT"
            else:
                asset_type = "DIGITAL_IO"
            
            item = {
                "name": io.get("comment", io.get("symbol", "Unknown")),
                "tag": io.get("symbol", ""),
                "site": "PLANT_A",
                "unit": unit,
                "system": system,
                "type": asset_type,
                "description": io.get("comment", ""),
                "location": f"Rack {io.get('rack', 0)}, Slot {io.get('slot', 0)}",
                "metadata": {
                    "address": io.get("address"),
                    "data_type": io.get("data_type"),
                    "module": module.get("module_name"),
                    "module_type": module.get("module_type"),
                    "channel": io.get("channel"),
                    "physical_location": io.get("physical_location"),
                    "wiring_diagram": io.get("wiring_diagram"),
                    "terminal_block": io.get("terminal_block"),
                    "wire_number": io.get("wire_number"),
                    "cable": io.get("cable"),
                    "conduit": io.get("conduit"),
                    "scaling_min": io.get("scaling_min"),
                    "scaling_max": io.get("scaling_max"),
                    "engineering_min": io.get("engineering_min"),
                    "engineering_max": io.get("engineering_max"),
                    "units": io.get("units")
                }
            }
            items.append(item)
    return items

def parse_pandid_data(pandid_data):
    """Parse P&ID objects into canonical format"""
    items = []
    for obj in pandid_data.get("objects", []):
        # Extract unit from object location
        location = obj.get("location", "")
        if "Unit 100" in location:
            unit = "UNIT_100"
            system = "FURNACE"
        elif "Unit 200" in location:
            unit = "UNIT_200"
            system = "COMPRESSOR" if "Compression" in location else "DISTILLATION"
        elif "Unit 300" in location:
            unit = "UNIT_300"
            system = "UTILITIES"
        elif "Unit 400" in location:
            unit = "UNIT_400"
            system = "STORAGE"
        else:
            unit = "UNKNOWN"
            system = "PROCESS"
        
        # Map object type to asset type
        object_type = obj.get("object_type", "")
        if object_type == "FURNACE":
            asset_type = "FURNACE"
        elif object_type == "COMPRESSOR":
            asset_type = "COMPRESSOR"
        elif object_type == "DISTILLATION_COLUMN":
            asset_type = "DISTILLATION_COLUMN"
        elif object_type == "PUMP":
            asset_type = "PUMP"
        elif object_type == "VALVE":
            asset_type = "VALVE"
        elif object_type == "PIPELINE":
            asset_type = "PIPELINE"
        else:
            asset_type = "EQUIPMENT"
        
        item = {
            "name": obj.get("description", obj.get("tag", "Unknown")),
            "tag": obj.get("tag", ""),
            "site": "PLANT_A",
            "unit": unit,
            "system": system,
            "type": asset_type,
            "description": obj.get("description", ""),
            "location": location,
            "metadata": {
                "object_id": obj.get("object_id"),
                "object_type": obj.get("object_type"),
                "coordinates": obj.get("coordinates"),
                "properties": obj.get("properties"),
                "connections": obj.get("connections"),
                "drawing_number": pandid_data.get("drawing_number"),
                "revision": pandid_data.get("revision")
            }
        }
        items.append(item)
    return items

def parse_cmm_data(cmm_data):
    """Parse CMMS asset data into canonical format"""
    items = []
    for asset in cmm_data.get("assets", []):
        # Extract unit from functional location
        func_location = asset.get("functional_location", "")
        if "UNIT_100" in func_location:
            unit = "UNIT_100"
            system = "FURNACE"
        elif "UNIT_200" in func_location:
            unit = "UNIT_200"
            system = "COMPRESSOR" if "COMPRESSOR" in func_location else "DISTILLATION"
        elif "UNIT_300" in func_location:
            unit = "UNIT_300"
            system = "UTILITIES"
        elif "UNIT_400" in func_location:
            unit = "UNIT_400"
            system = "STORAGE"
        else:
            unit = "UNKNOWN"
            system = "MAINTENANCE"
        
        # Map asset type
        asset_type = asset.get("asset_type", "")
        if asset_type == "INSTRUMENT":
            equipment_cat = asset.get("equipment_category", "")
            if "PRESSURE_TEMPERATURE" in equipment_cat:
                if "Temperature" in asset.get("asset_name", ""):
                    mapped_type = "TEMPERATURE_SENSOR"
                else:
                    mapped_type = "PRESSURE_SENSOR"
            else:
                mapped_type = "INSTRUMENT"
        elif asset_type == "ROTATING_EQUIPMENT":
            if "Compressor" in asset.get("asset_name", ""):
                mapped_type = "COMPRESSOR"
            elif "Pump" in asset.get("asset_name", ""):
                mapped_type = "PUMP"
            else:
                mapped_type = "ROTATING_EQUIPMENT"
        elif asset_type == "VALVE":
            mapped_type = "VALVE"
        else:
            mapped_type = asset_type
        
        item = {
            "name": asset.get("asset_name", "Unknown"),
            "tag": asset.get("asset_name", ""),
            "site": "PLANT_A",
            "unit": unit,
            "system": system,
            "type": mapped_type,
            "description": f"{asset.get('manufacturer', '')} {asset.get('model', '')}",
            "location": asset.get("location", ""),
            "metadata": {
                "asset_id": asset.get("asset_id"),
                "asset_type": asset.get("asset_type"),
                "functional_location": asset.get("functional_location"),
                "equipment_category": asset.get("equipment_category"),
                "manufacturer": asset.get("manufacturer"),
                "model": asset.get("model"),
                "serial_number": asset.get("serial_number"),
                "part_number": asset.get("part_number"),
                "installation_date": asset.get("installation_date"),
                "warranty_expiry": asset.get("warranty_expiry"),
                "last_maintenance": asset.get("last_maintenance"),
                "next_maintenance": asset.get("next_maintenance"),
                "maintenance_interval": asset.get("maintenance_interval"),
                "status": asset.get("status"),
                "criticality": asset.get("criticality"),
                "coordinates": asset.get("coordinates"),
                "specifications": asset.get("specifications"),
                "maintenance_history": asset.get("maintenance_history"),
                "spare_parts": asset.get("spare_parts")
            }
        }
        items.append(item)
    return items

def parse_dcs_data(dcs_data):
    """Parse DCS loop configuration into canonical format"""
    items = []
    for loop in dcs_data.get("control_loops", []):
        # Extract unit from functional location
        func_location = loop.get("functional_location", "")
        if "UNIT_100" in func_location:
            unit = "UNIT_100"
            system = "FURNACE"
        elif "UNIT_200" in func_location:
            unit = "UNIT_200"
            system = "COMPRESSOR" if "COMPRESSOR" in func_location else "DISTILLATION"
        elif "UNIT_300" in func_location:
            unit = "UNIT_300"
            system = "UTILITIES"
        elif "UNIT_400" in func_location:
            unit = "UNIT_400"
            system = "STORAGE"
        else:
            unit = "UNKNOWN"
            system = "DCS_CONTROL"
        
        # Determine loop type from loop ID
        loop_id = loop.get("loop_id", "")
        if "TIC" in loop_id:
            loop_type = "TEMPERATURE_CONTROL"
        elif "PIC" in loop_id:
            loop_type = "PRESSURE_CONTROL"
        elif "FIC" in loop_id:
            loop_type = "FLOW_CONTROL"
        elif "LIC" in loop_id:
            loop_type = "LEVEL_CONTROL"
        else:
            loop_type = "CONTROL_LOOP"
        
        item = {
            "name": loop.get("loop_name", "Unknown"),
            "tag": loop.get("loop_id", ""),
            "site": "PLANT_A",
            "unit": unit,
            "system": system,
            "type": loop_type,
            "description": f"PID Control Loop - {loop.get('controller_type', 'PID')}",
            "location": "DCS Configuration",
            "metadata": {
                "loop_id": loop.get("loop_id"),
                "loop_name": loop.get("loop_name"),
                "loop_type": loop.get("loop_type"),
                "functional_location": loop.get("functional_location"),
                "controller_type": loop.get("controller_type"),
                "pv_tag": loop.get("pv_tag"),
                "sp_tag": loop.get("sp_tag"),
                "op_tag": loop.get("op_tag"),
                "mode_tag": loop.get("mode_tag"),
                "alarm_tag": loop.get("alarm_tag"),
                "tuning_parameters": loop.get("tuning_parameters"),
                "alarm_limits": loop.get("alarm_limits"),
                "setpoint_limits": loop.get("setpoint_limits"),
                "process_variable": loop.get("process_variable"),
                "manipulated_variable": loop.get("manipulated_variable"),
                "disturbance_variables": loop.get("disturbance_variables"),
                "safety_interlocks": loop.get("safety_interlocks"),
                "operator_displays": loop.get("operator_displays"),
                "trends": loop.get("trends")
            }
        }
        items.append(item)
    return items
