// Mock API for static deployment
class MockAPI {
    constructor() {
        this.baseUrl = '';
        this.data = {
            plantVisibility: null,
            canonicalItems: [],
            pendingReview: [],
            ledger: []
        };
        this.loadData();
    }

    async loadData() {
        try {
            // Load plant visibility data
            const response = await fetch('./data/plant_visibility_data.json');
            this.data.plantVisibility = await response.json();
        } catch (error) {
            console.log('Using fallback data');
            this.data.plantVisibility = this.getFallbackPlantData();
        }
    }

    getFallbackPlantData() {
        return {
            "plant_name": "Deloitte Chemical Plant - Houston",
            "plant_type": "Ethylene Production Facility",
            "capacity": "500,000 tons/year ethylene",
            "units": [
                {
                    "unit_id": "UNIT_100",
                    "unit_name": "Furnace Area",
                    "description": "Ethylene Cracking Furnaces",
                    "total_equipment": 25,
                    "mapped_equipment": 8,
                    "coverage_percentage": 32,
                    "equipment": [
                        {
                            "tag": "F-101A",
                            "name": "Furnace A",
                            "type": "FURNACE",
                            "status": "MAPPED",
                            "sources": ["HISTORIAN", "PANDID", "CMMS", "DCS"],
                            "criticality": "CRITICAL"
                        }
                    ],
                    "missing_equipment": [
                        {
                            "tag": "F-101B/C/D",
                            "name": "Furnaces B, C, D",
                            "type": "FURNACE",
                            "criticality": "CRITICAL",
                            "impact": "Complete furnace visibility"
                        }
                    ]
                }
            ],
            "overall_metrics": {
                "total_equipment": 95,
                "mapped_equipment": 19,
                "overall_coverage": 20,
                "critical_equipment_mapped": 8,
                "critical_equipment_total": 25,
                "critical_coverage": 32,
                "safety_systems_mapped": 1,
                "safety_systems_total": 8,
                "safety_coverage": 12
            }
        };
    }

    async fetch(url, options = {}) {
        const path = url.replace('http://localhost:8000', '');
        
        // Simulate network delay
        await new Promise(resolve => setTimeout(resolve, 300));

        switch (path) {
            case '/health':
                return { status: 'ok' };

            case '/canon/plant-visibility':
                return this.data.plantVisibility;

            case '/canon/plant-mapping':
                return {
                    ...this.data.plantVisibility,
                    canonical_items_count: 35,
                    pending_items_count: 12
                };

            case '/canon/items':
                return {
                    total_canonical: this.data.canonicalItems.length,
                    total_pending: this.data.pendingReview.length,
                    canonical_items: this.data.canonicalItems,
                    pending_review: this.data.pendingReview
                };

            case '/canon/discover-equipment':
                const equipmentType = new URLSearchParams(url.split('?')[1] || '').get('equipment_type') || 'all';
                return this.getMockDiscoveredEquipment(equipmentType);

            case '/canon/ingest-discovered':
                return {
                    ingested_count: 5,
                    published: 3,
                    pending_review: 2
                };

            case '/canon/publish':
                return { published: 1 };

            case '/ledger/blocks':
                return this.data.ledger;

            case '/ledger/append':
                const body = JSON.parse(options.body || '{}');
                const newBlock = {
                    index: this.data.ledger.length,
                    timestamp: Math.floor(Date.now() / 1000),
                    payload: body,
                    hash: this.generateHash(JSON.stringify(body))
                };
                this.data.ledger.push(newBlock);
                return newBlock;

            default:
                throw new Error(`Mock API: ${path} not found`);
        }
    }

    getMockDiscoveredEquipment(type) {
        const equipment = {
            furnace: [
                { device_name: "Furnace F-101B", device_type: "FURNACE", location: "Unit 100", criticality: "CRITICAL" },
                { device_name: "Furnace F-101C", device_type: "FURNACE", location: "Unit 100", criticality: "CRITICAL" }
            ],
            compressor: [
                { device_name: "Compressor C-202", device_type: "COMPRESSOR", location: "Unit 200", criticality: "CRITICAL" }
            ],
            column: [
                { device_name: "Column T-202", device_type: "DISTILLATION_COLUMN", location: "Unit 200", criticality: "CRITICAL" }
            ],
            safety: [
                { device_name: "ESD System", device_type: "SAFETY_SYSTEM", location: "Plant Wide", criticality: "CRITICAL" }
            ],
            utility: [
                { device_name: "Cooling Tower CT-301", device_type: "COOLING_TOWER", location: "Unit 300", criticality: "HIGH" }
            ],
            all: [
                { device_name: "Furnace F-101B", device_type: "FURNACE", location: "Unit 100", criticality: "CRITICAL" },
                { device_name: "Compressor C-202", device_type: "COMPRESSOR", location: "Unit 200", criticality: "CRITICAL" },
                { device_name: "Column T-202", device_type: "DISTILLATION_COLUMN", location: "Unit 200", criticality: "CRITICAL" },
                { device_name: "ESD System", device_type: "SAFETY_SYSTEM", location: "Plant Wide", criticality: "CRITICAL" },
                { device_name: "Cooling Tower CT-301", device_type: "COOLING_TOWER", location: "Unit 300", criticality: "HIGH" }
            ]
        };

        const items = equipment[type] || equipment.all;
        return {
            discovered_count: items.length,
            discovered_items: items
        };
    }

    generateHash(str) {
        // Simple hash function for demo
        let hash = 0;
        for (let i = 0; i < str.length; i++) {
            const char = str.charCodeAt(i);
            hash = ((hash << 5) - hash) + char;
            hash = hash & hash; // Convert to 32-bit integer
        }
        return Math.abs(hash).toString(16);
    }
}

// Initialize mock API
window.mockAPI = new MockAPI();

// Override fetch to use mock API
const originalFetch = window.fetch;
window.fetch = async function(url, options) {
    if (url.startsWith('http://localhost:8000')) {
        return mockAPI.fetch(url, options);
    }
    return originalFetch(url, options);
};


