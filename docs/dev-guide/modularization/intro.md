# Modularization

HOT has many tools which have similar requirements for backend and
frontend functionality. To reduce long-term maintainance and code
duplication, it's better to have the shared functionality in
standalone modules. The other advantage of small sharable modules is
it's much easy to enhance or debug when not buried in much larger
prohects.

Each tool is independent, but shares components and approaches where it
can. [Portal](projects/portal.md) is the primary entry point and interface tying our tools together.

## Shared across tools

- **Login and accounts:** the same HOT Login account is available in every
  tool. It covers signup / login, the user menu, API tokens, data deletion
  requests, organisations, teams, roles and notifications.
- **UI / UX:** shared design definitions and [UI components](https://github.com/hotosm/ui),
  look across tools (see [frontend](modules/frontend.md)).
- **Task splitting:** [Area Splitter](https://github.com/hotosm/field-tm/tree/dev/src/backend/packages/area-splitter)
  is used by FieldTM and DroneTM.
- **AI chatbot / FAQ:** an [experimental assistant](https://github.com/hotosm/docs/tree/main/chat)
  answers small questions about tools / E2E. We are deciding if we can centralize and
  serve TM, Portal, FieldTM and others all from one service.
- **Learning:** [learning.hotosm.org](https://learning.hotosm.org). We are working with the Connect & Learn team on a consistent approach to
  learning material for tools, in multiple languages.
- **Data standards:** all data we create (map data, AI training data,
  imagery, etc) should be catalogued using [STAC](https://stacspec.org).
  This will let Portal search open data from any tool.
- **Development practices:** one set of [practices](dev-practices.md) for all
  contributors.

## Backend

Backend Python modules are released on
[PyPi](https://pypi.org) to be installed across multiple services.

See the [backend](modules/backend.md) page for more info.

## Frontend

As a form of standardization, we mostly use [Svelte](https://svelte.dev/) as
our frontend framework (see [decision 0015](decisions/0015-frontend-right-tool.md)).

Many services have common UI components that can be shared (headers,
buttons, sidebars, etc).

We also use frontend map libraries extensively (obviously).

Currently we favour [OpenLayers](https://openlayers.org/) due to it's
breadth of functionality.

See the [frontend](modules/frontend.md) page for more info.
