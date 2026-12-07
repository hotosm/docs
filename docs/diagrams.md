# How does everything fit together?

The HOT Tech Team is working to improve the user experience across
multiple tools, and working towards an end to end data flow between
projects.

During disaster response, or a humanitarian mapping campaign, a project
manager or mapper may require:

- High quality base imagery.
- Remotely mapped features, derived from this imagery.
- Field-verified information about these features.
- Data exported in a useful format for further analysis.

The goal of our proposed
[E2E Flow](https://hotosm.github.io/e2e-mapping) is to fill in these
gaps to aid an effective response.

## E2E

<div class="diagram-key">
  <strong>Legend</strong>
  <span class="key-box key-hot">Maintained by HOT</span>
  <span class="key-box key-external">External</span>
  <span><span class="key-line key-main"></span>Main path</span>
  <span><span class="key-line"></span>Other inputs / outputs</span>
  <span><span class="key-line key-planned"></span>Planned / optional</span>
</div>

### 1. Imagery

```mermaid
flowchart LR
  subgraph Capture["Capture"]
    direction TB
    Drones@{ img: "/images/logos/drone-icon.svg", label: "Drones", pos: "b", w: 56, h: 56 }
    GCP@{ img: "/images/logos/transmitter.svg", label: "Ground Control Points (GNSS survey)", pos: "b", w: 52, h: 52 }
    Satellite@{ img: "/images/logos/satellite-icon.svg", label: "Open Satellite Imagery", pos: "b", w: 54, h: 54 }
  end

  subgraph FlightApps["Flight Apps"]
    subgraph Proprietary["Proprietary"]
      direction TB
      DroneDeploy@{ img: "/images/logos/dronedeploy-logo.svg", label: "DroneDeploy", pos: "b", w: 120, h: 50 }
      Litchi@{ img: "/images/logos/litchi-logo.png", label: "Litchi", pos: "b", w: 92, h: 50 }
      DJIFly@{ img: "/images/logos/dji-logo.svg", label: "DJI Fly / Pilot 2", pos: "b", w: 92, h: 50 }
      Potensic@{ img: "/images/logos/potensic-logo.jpg", label: "Potensic Pro / Eve", pos: "b", w: 48, h: 48 }
    end
    subgraph OpenGCS["Open-Source"]
      direction LR
      QGroundControl@{ img: "/images/logos/qgroundcontrol-logo.svg", label: "QGroundControl (ground station)", pos: "b", w: 52, h: 52 }
      ArduPilot@{ img: "/images/logos/ardupilot-logo.svg", label: "ArduPilot (autopilot)", pos: "b", w: 120, h: 20 }
      PX4@{ img: "/images/logos/px4-logo.svg", label: "PX4 (autopilot)", pos: "b", w: 84, h: 40 }
    end
  end

  subgraph HOT["Maintained by HOT"]
    direction TB
    DroneTM@{ img: "/images/logos/hot-drone-icon.svg", label: "DroneTM", pos: "b", w: 48, h: 48 }
    ScaleODM@{ img: "/images/logos/scaleodm-logo.svg", label: "ScaleODM", pos: "b", w: 48, h: 48 }
    OAM@{ img: "/images/logos/hot-oam-icon.svg", label: "OpenAerialMap", pos: "b", w: 48, h: 48 }
  end

  subgraph Processing["Processing"]
    direction TB
    ODM@{ img: "/images/logos/odm-logo.svg", label: "OpenDroneMap", pos: "b", w: 120, h: 40 }
  end

  Mapping@{ img: "/images/logos/user-icon.svg", label: "Mapping tools (TM, fAIr, FieldTM, iD, JOSM, QGIS)", pos: "b", w: 52, h: 52 }

  %% Main path edges come first, as linkStyle styles them by position.
  Drones == "1. Raw photos (file)" ==> DroneTM
  DroneTM == "2. Processing job (API)" ==> ScaleODM
  ScaleODM == "3. Autoscaled tasks" ==> ODM
  ODM == "4. Orthophoto, DEM, 3D (file)" ==> DroneTM
  DroneTM == "5. Orthophoto + metadata (API)" ==> OAM
  OAM == "6. Imagery tiles (link) or download (file)" ==> Mapping
  DroneTM -- "Waypoint file (file)" --> FlightApps
  FlightApps -- "Flight control" --> Drones
  GCP -- "GCP coordinates (file)" --> DroneTM
  Satellite -- "Partner imagery (link, STAC)" --> OAM
  QGroundControl -- "MAVLink" --- ArduPilot
  QGroundControl -- "MAVLink" --- PX4

  linkStyle default stroke:#A0A6AE
  linkStyle 0,1,2,3,4,5 stroke:#1F2937

  style HOT fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style FlightApps fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style Proprietary fill:#FFF9C3,stroke:#FAA71E,stroke-width:1px
  style OpenGCS fill:#FFF9C3,stroke:#FAA71E,stroke-width:1px
  style Capture fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style Processing fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
```

All processed imagery ends up in **OpenAerialMap**, the platform from which
apps read the data later (as a basemap).

### 2. Remote Mapping

```mermaid
flowchart LR
  subgraph HOT["Maintained by HOT"]
    direction TB
    OAM@{ img: "/images/logos/hot-oam-icon.svg", label: "OpenAerialMap", pos: "b", w: 48, h: 48 }
    FAIR@{ img: "/images/logos/hot-fair-icon.svg", label: "fAIr", pos: "b", w: 48, h: 48 }
    TM@{ img: "/images/logos/hot-tm-icon.svg", label: "Tasking Manager", pos: "b", w: 48, h: 48 }
    Sandbox@{ img: "/images/logos/generic-data-icon.svg", label: "TM Sandbox", pos: "b", w: 48, h: 48 }
  end

  subgraph External["External Ecosystem"]
    direction TB
    MapSwipe@{ img: "/images/logos/mapswipe-logo.svg", label: "MapSwipe", pos: "b", w: 54, h: 54 }
    subgraph Editors["OSM Editors (also JOSM)"]
      iD@{ img: "/images/logos/id-logo.png", label: "iD", pos: "b", w: 48, h: 48 }
      Rapid@{ img: "/images/logos/rapid-logo.png", label: "Rapid", pos: "b", w: 96, h: 40 }
    end
    Overture@{ img: "/images/logos/overture-logo.svg", label: "Overture / other data", pos: "b", w: 52, h: 50 }
    HuggingFace@{ img: "/images/logos/huggingface-logo.svg", label: "Hugging Face", pos: "b", w: 48, h: 48 }
    Panoramax@{ img: "/images/logos/panoramax-logo.svg", label: "Panoramax (humanitarian instance)", pos: "b", w: 52, h: 52 }
  end

  OSM@{ img: "/images/logos/osm-logo.svg", label: "OpenStreetMap", pos: "b", w: 80, h: 80 }
  ProjectData@{ img: "/images/logos/database-icon.svg", label: "Non-OSM data, for visualisation in <a href='#4-data-insights'>Data Insights tools</a>", pos: "b", w: 52, h: 52 }

  %% Main path edges come first, as linkStyle styles them by position.
  OAM == "Imagery (link, TMS)" ==> TM
  TM == "Tasks (link)" ==> Editors
  Editors == "Edits (API)" ==> OSM
  OAM -- "Imagery (link, TMS)" --> FAIR
  FAIR <-- "Predictions out, validated results back (fAIrSwipe API)" --> MapSwipe
  FAIR -- "Training data + models (file)" --> HuggingFace
  OSM -- "Existing map data (API)" --> TM
  TM -- "Map outside OSM" --> Sandbox
  Overture -- "Reference data (file)" --> Sandbox
  Sandbox -- "Conflated data (API)" --> OSM
  Sandbox -- "Export (file)" --> ProjectData
  FAIR -. "Predictions to validate (planned)" .-> TM
  Panoramax -. "Street-level imagery (planned 2027)" .-> FAIR

  linkStyle default stroke:#A0A6AE
  linkStyle 0,1,2 stroke:#1F2937

  style HOT fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style External fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style Editors fill:#FFF9C3,stroke:#FAA71E,stroke-width:1px
```

Notes:

- Using fAIr is optional. Many TM projects use OAM imagery directly.
- fAIr predictions are **not imported into OSM directly**. They go to TM for
  review. Conflation into OSM is only feasible after human review.
- Non-OSM data can be mapped in TM "Sandbox" project, and the final data
  can be visualized in uMap, QGIS, and other tools.
- Street level imagery feature detection is also a possibility via fAIr
  in 2027 (using Panoramax imagery).

### 3. Field Mapping

```mermaid
flowchart LR
  OSM@{ img: "/images/logos/osm-logo.svg", label: "OpenStreetMap", pos: "b", w: 80, h: 80 }

  subgraph HOT["Maintained by HOT"]
    direction TB
    OAM@{ img: "/images/logos/hot-oam-icon.svg", label: "OpenAerialMap", pos: "b", w: 48, h: 48 }
    FieldTM@{ img: "/images/logos/hot-field-icon.svg", label: "Field Mapping TM", pos: "b", w: 48, h: 48 }
    ChatMap@{ img: "/images/logos/hot-chatmap-icon.svg", label: "ChatMap", pos: "b", w: 48, h: 48 }
  end

  subgraph Survey["Survey Apps"]
    direction TB
    ODK@{ img: "/images/logos/odk-logo.svg", label: "ODK (also Kobo, Ona)", pos: "b", w: 100, h: 55 }
    QField@{ img: "/images/logos/qgis-logo.svg", label: "QField", pos: "b", w: 54, h: 54 }
  end

  subgraph OSMApps["Simple OSM Apps"]
    direction TB
    EveryDoor@{ img: "/images/logos/everydoor-logo.svg", label: "Every Door", pos: "b", w: 40, h: 40 }
    StreetComplete@{ img: "/images/logos/streetcomplete-logo.svg", label: "StreetComplete", pos: "b", w: 40, h: 40 }
    CoMaps@{ img: "/images/logos/comaps-logo.png", label: "CoMaps", pos: "b", w: 40, h: 40 }
  end

  subgraph Community["Different community data platforms"]
    direction TB
    CoMapeo@{ img: "/images/logos/comapeo-logo.png", label: "CoMapeo", pos: "b", w: 40, h: 40 }
  end

  subgraph Chat["Chat Apps"]
    direction TB
    WhatsApp@{ img: "/images/logos/whatsapp-logo.svg", label: "WhatsApp", pos: "b", w: 32, h: 32 }
    Telegram@{ img: "/images/logos/telegram-logo.svg", label: "Telegram", pos: "b", w: 32, h: 32 }
    Signal@{ img: "/images/logos/signal-logo.svg", label: "Signal", pos: "b", w: 32, h: 32 }
  end
  StreetCam@{ img: "/images/logos/user-icon.svg", label: "Phone / 360 camera", pos: "b", w: 52, h: 52 }
  subgraph StreetLevel["Street-level Imagery"]
    Panoramax@{ img: "/images/logos/panoramax-logo.svg", label: "Panoramax", pos: "b", w: 52, h: 52 }
  end
  ProjectData@{ img: "/images/logos/database-icon.svg", label: "Non-OSM data, for visualisation in <a href='#4-data-insights'>Data Insights tools</a>", pos: "b", w: 52, h: 52 }

  %% Main path edges come first, as linkStyle styles them by position.
  OAM == "Basemap (link / PMTiles file)" ==> FieldTM
  FieldTM <== "Forms, tasks + submissions (API)" ==> Survey
  FieldTM == "Verified features (API)" ==> OSM
  OSM -- "Existing features (API)" --> FieldTM
  FieldTM -- "Task area (link / QR)" --> OSMApps
  OSMApps -- "Edits (API)" --> OSM
  CoMapeo -- "Observations (file)" --> ProjectData
  FieldTM -- "Survey data (file)" --> ProjectData
  Chat -- "Locations + media (file / bot)" --> ChatMap
  ChatMap -- "Map data (file)" --> ProjectData
  StreetCam -- "Street-level photos (file)" --> Panoramax
  Panoramax -- "Street-level imagery feature tagging, e.g. Fotoshi" --> OSM
  ChatMap -. "Geotagged photos (planned)" .-> Panoramax
  ProjectData -. "Merge into OSM (optional)" .-> OSM
  %% Invisible link: keeps CoMapeo beside the other apps without implying a FieldTM integration.
  FieldTM ~~~ Community

  linkStyle default stroke:#A0A6AE
  linkStyle 0,1,2 stroke:#1F2937

  style HOT fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style Survey fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style OSMApps fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style Community fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style StreetLevel fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style Chat fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
```

Street-level imagery is captured on the ground too, with a phone or a
360 camera, then uploaded to Panoramax. Mappers can then view it inside
most OSM editors.

CoMapeo is built for communities who keep their own data. It works
offline, syncs between phones, and never writes to OSM, so its data
only leaves when the community exports it.

Not all field data belongs in OSM. For example, a health facility
assessment, or survey questions specific to a single project. This data
stays in FieldTM, CoMapeo or ChatMap, and can be exported for use in the
Data Insights stage below.

### 4. Data Insights

```mermaid
flowchart LR
  OSM@{ img: "/images/logos/osm-logo.svg", label: "OpenStreetMap", pos: "b", w: 80, h: 80 }
  ProjectData@{ img: "/images/logos/database-icon.svg", label: "Non-OSM data", pos: "b", w: 52, h: 52 }

  subgraph HOT["Maintained by HOT"]
    direction TB
    RawDataAPI@{ img: "/images/logos/hot-logo.svg", label: "Raw Data API", pos: "b", w: 96, h: 58 }
    ExportTool@{ img: "/images/logos/hot-export-icon.svg", label: "Export Tool", pos: "b", w: 48, h: 48 }
    UMap@{ img: "/images/logos/hot-umap-icon.svg", label: "uMap", pos: "b", w: 48, h: 48 }
    Portal@{ img: "/images/logos/hot-portal-icon.svg", label: "Portal (dashboards planned)", pos: "b", w: 48, h: 48 }
  end

  subgraph Analytics["Analytics"]
    ohsomeNow@{ img: "/images/logos/ohsomenow-logo.svg", label: "ohsomeNow Statistics", pos: "b", w: 120, h: 35 }
  end

  subgraph Outputs["Analysis & Distribution"]
    direction TB
    HDX@{ img: "/images/logos/humdata-logo.svg", label: "Humanitarian Data Exchange", pos: "b", w: 70, h: 68 }
    QGIS@{ img: "/images/logos/qgis-logo.svg", label: "QGIS", pos: "b", w: 54, h: 54 }
  end

  %% Main path edges come first, as linkStyle styles them by position.
  OSM == "Filtered extracts (API)" ==> RawDataAPI
  RawDataAPI == "Extracts (API)" ==> ExportTool
  ExportTool == "GIS data (file)" ==> QGIS
  ExportTool == "Map layers (file)" ==> UMap
  OSM -- "Historical analysis" --> ohsomeNow
  RawDataAPI -- "Country datasets (API)" --> HDX
  ProjectData -- "Project data (file)" --> UMap
  ProjectData -- "Project data (file)" --> QGIS
  ohsomeNow -- "Statistics & trends" --> QGIS
  RawDataAPI -- "Data extracts (API)" --> Portal
  ProjectData -. "Dashboards (planned)" .-> Portal

  linkStyle default stroke:#A0A6AE
  linkStyle 0,1,2,3 stroke:#1F2937

  style HOT fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style Analytics fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
  style Outputs fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
```
