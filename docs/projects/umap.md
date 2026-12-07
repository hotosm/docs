# uMap

[umap.hotosm.org](https://umap.hotosm.org) is HOT's instance of
[uMap](https://umap-project.org), a tool for making shareable web maps.

!!! note

    uMap is not a HOT tool. It is built and maintained by the uMap
    community. HOT runs an instance with its own branding and configuration.

## What it's for

uMap is the quickest way to put data from HOT's tools on a map that anyone
can open, with no GIS skills needed. Use it to share results with
communities, partners or responders, or embed a map in a website.

A typical map has three parts:

| Layer         | Where it comes from                          | Format         |
| ------------- | -------------------------------------------- | -------------- |
| Your data     | ChatMap, Field-TM, or any GeoJSON / CSV      | GeoJSON        |
| Context (OSM) | Export Tool: roads, buildings, health sites  | GeoJSON        |
| Background    | OpenAerialMap imagery, or a standard OSM map | Tile URL (XYZ) |

## Share results on a map

### 1. Export your data

- **ChatMap:** open the exported chat in
  [ChatMap](https://chatmap.hotosm.org), remove any points you don't want
  to share, then click **Download** to get a GeoJSON file.
- **Field-TM:** download the project submissions from the project page.
- **OSM data for context:** in the [Export Tool](https://export.hotosm.org),
  draw your area, pick only the features you need (e.g. health facilities,
  main roads) and choose GeoJSON. Keep layers small: uMap slows down with
  tens of thousands of features.

### 2. Create the map

1. Log in to [umap.hotosm.org](https://umap.hotosm.org) and create a map.
2. Click **Import data** and import each file into its own layer, so
   viewers can switch layers on and off.
3. Set each layer's name, colour and icon.
4. Choose what appears in the popup when someone clicks a feature (e.g. the
   ChatMap message and photo).

### 3. Add imagery (optional)

Recent drone or satellite imagery makes a map much easier for a community
to recognise.

1. Find the image in the
   [OAM catalogue](https://api.imagery.hotosm.org/browser/) and copy its
   item ID.
2. Build the tile URL (see
   [using imagery](https://docs.imagery.hotosm.org/usage/using-imagery/)):

   ```text
   https://api.imagery.hotosm.org/raster/collections/openaerialmap/items/{item_id}/tiles/WebMercatorQuad/{z}/{x}/{y}?assets=visual
   ```

3. In the map settings, open **Custom background**, paste the URL into the
   URL template and credit the imagery in the attribution field.

### 4. Share it

Save the map, check who can view and edit it, then share the link or embed
it in a website.

## More info

- [uMap documentation](https://docs.umap-project.org)
- [uMap source code](https://github.com/umap-project/umap)
- [ChatMap docs](https://github.com/hotosm/chatmap/tree/master/docs)
