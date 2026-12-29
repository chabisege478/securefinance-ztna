import json
from pathlib import Path

path = Path(
    "monitoring/grafana/dashboards/securefinance-security.json"
)

dashboard = json.loads(path.read_text())
panels = dashboard["panels"]

ds = {"type": "loki", "uid": "loki"}

titles = {
    "Web/API Honeypot Requests",
    "Web/API Honeypot Recent Events"
}

# Éviter les doublons lors d'une nouvelle exécution
panels[:] = [
    p for p in panels
    if p.get("title") not in titles
]

next_id = max(
    (p.get("id", 0) for p in panels),
    default=0
) + 1

y = max(
    (
        p["gridPos"]["y"] + p["gridPos"]["h"]
        for p in panels
    ),
    default=0
)

query = (
    '{service="web-honeypot"} | json '
    '| event="web_honeypot_request" '
    '| __error__=""'
)

panels.append({
    "id": next_id,
    "title": "Web/API Honeypot Requests",
    "type": "stat",
    "datasource": ds,
    "gridPos": {"x": 0, "y": y, "w": 24, "h": 5},
    "targets": [{
        "refId": "A",
        "datasource": ds,
        "editorMode": "code",
        "queryType": "instant",
        "expr": (
            "sum(count_over_time("
            + query
            + " [$__range])) or vector(0)"
        )
    }],
    "fieldConfig": {
        "defaults": {
            "color": {"mode": "fixed", "fixedColor": "orange"}
        },
        "overrides": []
    },
    "options": {
        "colorMode": "value",
        "graphMode": "none",
        "reduceOptions": {
            "calcs": ["lastNotNull"],
            "fields": "",
            "values": False
        }
    }
})

panels.append({
    "id": next_id + 1,
    "title": "Web/API Honeypot Recent Events",
    "type": "logs",
    "datasource": ds,
    "gridPos": {"x": 0, "y": y + 5, "w": 24, "h": 10},
    "targets": [{
        "refId": "A",
        "datasource": ds,
        "editorMode": "code",
        "queryType": "range",
        "expr": query
    }],
    "options": {
        "showTime": True,
        "sortOrder": "Descending",
        "wrapLogMessage": True
    }
})

dashboard["version"] = dashboard.get("version", 0) + 1

path.write_text(
    json.dumps(dashboard, indent=2, ensure_ascii=False)
)

print("Panneaux Web/API ajoutés avec succès")
print("Nombre total de panneaux :", len(panels))
