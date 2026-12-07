# Welcome to HOTOSM's Docs

📖 Welcome to the HOT Technical [documentation](https://docs.hotosm.org)
for all of our open-source tools.

This website is primary an index linking to the documentation for each
specific tool, including including setup and usage instructions, API
documentation, and product roadmaps.

This documentation is available under the `Projects` section in the sidebar.

The following additional documentation is provided:

- A high level overview of how our tools inter-relate and can be used to
  form an End-To-End mapping workflow.
- Information on our development practices at HOT.
- Our community code of conduct for contribution.
- Our privacy policy for most of our tools.
- Developer guidelines and information to assist the development workflow.

HOT is working towards the modularization of our code to improve
maintainability and implement an end-to-end user flow between multiple
tools. There is more info about [modularization](dev-guide/modularization/intro.md) of our code.

## The HOT Ecosystem of Tools

<div class="diagram-key">
  <strong>Legend</strong>
  <span class="key-box key-hot">Maintained by HOT</span>
  <span class="key-box key-external">External</span>
  <span><span class="key-line key-main"></span>Main flow</span>
  <span><span class="key-line key-portal"></span>Portal link</span>
</div>

```mermaid
flowchart LR
  subgraph PortalBox["HOT Portal: one login, linking the tools and project pages from every stage"]
    Portal@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-portal-icon.svg", label: "Portal", pos: "b", w: 64, h: 64 }
  subgraph Imagery["1) Imagery"]
    direction TB
    OAM@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-oam-icon.svg", label: "OpenAerialMap", pos: "b", w: 48, h: 48 }
    DroneTM@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-drone-icon.svg", label: "DroneTM", pos: "b", w: 48, h: 48 }
  end

  subgraph HOTDigitization["2) Remote Mapping"]
    direction TB
    TM@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-tm-icon.svg", label: "Tasking Manager", pos: "b", w: 48, h: 48 }
    FAIR@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-fair-icon.svg", label: "fAIr", pos: "b", w: 48, h: 48 }
  end

  subgraph FieldMapping["3) Field Mapping"]
    direction TB
    ChatMap@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-chatmap-icon.svg", label: "ChatMap", pos: "b", w: 48, h: 48 }
    FieldTM@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-field-icon.svg", label: "Field Mapping TM", pos: "b", w: 48, h: 48 }
    subgraph MappingApps["Mapping tools (e.g.)"]
      direction LR
      ODK@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/odk-logo.svg", label: "ODK", pos: "b", w: 60, h: 33 }
      QField@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/qgis-logo.svg", label: "QField", pos: "b", w: 36, h: 36 }
      Panoramax@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/panoramax-logo.svg", label: "Panoramax", pos: "b", w: 36, h: 36 }
    end
  end

  subgraph DataAccess["4) Data Insights"]
    direction TB
    ExportTool@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-export-icon.svg", label: "Export Tool", pos: "b", w: 48, h: 48 }
    UMap@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/hot-umap-icon.svg", label: "uMap", pos: "b", w: 48, h: 48 }
  end
  end

  subgraph External["External"]
    OSM@{ img: "https://raw.githubusercontent.com/hotosm/docs/main/docs/images/logos/osm-logo.svg", label: "OpenStreetMap", pos: "b", w: 96, h: 58 }
  end

  %% Main path edges come first, then the Portal links, as linkStyle styles them by position.
  Imagery ==> HOTDigitization
  HOTDigitization ==> FieldMapping
  FieldMapping ==> DataAccess
  HOTDigitization ==> OSM
  OSM <==> FieldMapping
  OSM ==> DataAccess
  Portal --- Imagery
  Portal --- HOTDigitization
  Portal --- FieldMapping
  Portal <-- "Data extracts (export APIs, optional)" --> DataAccess

  linkStyle 0,1,2,3,4,5 stroke:#1F2937
  linkStyle 6,7,8,9 stroke:#D73F3F,stroke-width:3px

  style PortalBox fill:#FFFFFF,stroke:#D73F3F,stroke-width:2px,stroke-dasharray:6 4
  style Imagery fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style HOTDigitization fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style FieldMapping fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style DataAccess fill:#FDD0D6,stroke:#D73F3F,stroke-width:2px
  style MappingApps fill:#FFF59B,stroke:#FAA71E,stroke-width:1px
  style External fill:#FFF59B,stroke:#FAA71E,stroke-width:2px
```

For a deeper dive into each stage, see the [detailed diagrams](diagrams.md).
