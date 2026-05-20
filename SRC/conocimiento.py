reglas = {

    "Portal Norte": {
        "conexiones": ["Calle 100", "Suba"],
        "costos": {
            "Calle 100": 7,
            "Suba": 10
        }
    },

    "Calle 100": {
        "conexiones": ["Portal Norte", "Museo Nacional"],
        "costos": {
            "Portal Norte": 7,
            "Museo Nacional": 8
        }
    },

    "Suba": {
        "conexiones": ["Portal Norte", "Portal Américas"],
        "costos": {
            "Portal Norte": 10,
            "Portal Américas": 6
        }
    },

    "Portal Américas": {
        "conexiones": ["Suba", "Portal Sur"],
        "costos": {
            "Suba": 6,
            "Portal Sur": 5
        }
    },

    "Museo Nacional": {
        "conexiones": ["Calle 100", "Portal Sur"],
        "costos": {
            "Calle 100": 8,
            "Portal Sur": 12
        }
    },

    "Portal Sur": {
        "conexiones": ["Portal Américas", "Museo Nacional"],
        "costos": {
            "Portal Américas": 5,
            "Museo Nacional": 12
        }
    }
}

heuristica = {
    "Portal Norte": 15,
    "Calle 100": 10,
    "Suba": 8,
    "Portal Américas": 4,
    "Museo Nacional": 6,
    "Portal Sur": 0
}