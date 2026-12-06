---
confidence: low
created: 2026-08-04
source: https://github.com/milos-agathon/forge3d
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# milos-agathon/forge3d

> Nguồn: https://github.com/milos-agathon/forge3d

Branches Tags 

Open more actions menu 

Latest commit 

History 
2,111 Commits 
2,111 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .cargo | .cargo | .cargo | | |
| .claude | .claude | .claude | | |
| .github | .github | .github | | |
| assets | assets | assets | | |
| bench/ upload_policies | bench/ upload_policies | bench/ upload_policies | | |
| benches | benches | benches | | |
| cmake | cmake | cmake | | |
| data | data | data | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| python | python | python | | |
| scripts | scripts | scripts | | |
| shaders/ contracts | shaders/ contracts | shaders/ contracts | | |
| specs/ 001-diagnostics-support-matrices | specs/ 001-diagnostics-support-matrices | specs/ 001-diagnostics-support-matrices | | |
| src | src | src | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| .pre-commit-config.yaml | .pre-commit-config.yaml | .pre-commit-config.yaml | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CMakeLists.txt | CMakeLists.txt | CMakeLists.txt | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| LICENSE-APACHE | LICENSE-APACHE | LICENSE-APACHE | | |
| MANIFEST.in | MANIFEST.in | MANIFEST.in | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| build.rs | build.rs | build.rs | | |
| conftest.py | conftest.py | conftest.py | | |
| pyproject.toml | pyproject.toml | pyproject.toml | | |
| pytest.ini | pytest.ini | pytest.ini | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Path-traced terrain and cartography for Python. Rust + WebGPU underneath. Real elevation data in, print-resolution maps out. 

Mount Shasta , path-traced with global illumination and terrain shadows. Drag to orbit it live › ·  USGS 3DEP elevation  ·  23 cloud-free Sentinel-2 composites 
Install 

pip install forge3d 
Optional extras pip install " forge3d[jupyter] " # notebook widget support pip install " forge3d[datasets] " # on-demand sample datasets pip install " forge3d[all] " # everything 
Sixty seconds to a render 

import forge3d as f3d dem_path = f3d . fetch_dem ( "rainier" ) with f3d . open_viewer_async ( terrain_path = dem_path , width = 1440 , height = 900 ) as viewer : viewer . set_z_scale ( 1.5 ) viewer . set_orbit_camera ( phi_deg = 28 , theta_deg = 55 , radius = 48000 , fov_deg = 42 ) viewer . set_sun ( azimuth_deg = 302 , elevation_deg = 24 ) viewer . snapshot ( "rainier.png" , width = 1920 , height = 1080 ) 
fetch_dem pulls the elevation model, the viewer opens a real window you can orbit,
and snapshot writes the frame at whatever resolution you ask for. 
Population and thematic rasters 

You can now turn a population raster into a continuous raised, shaded surface,
give each land-cover class its own colour, or show two variables together with
a 3×3 colour matrix . For example, height can show population density while
colour shows how it has changed. 
RasterHeightSurfaceStyle , CategoricalRasterStyle and BivariateRasterStyle plug into MapScene using prepared arrays or local raster files. Missing cells
stay empty, units and class boundaries remain explicit, and the styles return
legend data with the labels and ranges needed to explain the map. You can save
and reload the styled scene through the existing scene-bundle workflow. 
See the raster styling guide and the runnable public-API example . 
Made with forge3d 

Every map below is rendered end to end by forge3d — titles, legends and scale bars
included. Nothing here was hand-edited or composited in another tool. 

| Lyon, LOD2 buildings CityGML extrusion over RGE ALTI terrain | Egypt, population GHSL R2023A density over shaded relief | France, climate TerraClimate temperature × precipitation |
|---|---|---| 

| Iberia, land cover 2024 — Sentinel-2 at 10 m classified over terrain, legend composed in-engine | Germany, hydrology — HydroSHEDS rivers and lakes over a hypsometric DEM |
|---|---| 

Türkiye, population density — a million WorldPop 2020 cells extruded on a log scale, labelled and lit in a single pass 

| | And it moves. Volumetric smoke driven by HRRR forecast fields, advected across California through the summer 2025 fire season and rendered frame by frame — same scene graph as the stills, one camera, no compositing. Scenes are driven from Python end to end, so a time axis is just another loop: fetch the fields, step the clock, call snapshot , hand the frames to ffmpeg. |
|---|---| 
The renders above are downsampled for this page. Full-resolution masters — up to 7200×7200 — are on the gallery . 
What forge3d covers 

| Terrain | Interactive viewing via open_viewer_async() and ViewerHandle ; snapshots from GeoTIFF or numpy DEMs; clipmaps for large regions |
|---|---|
| Rendering | Path tracing, PBR materials, subsurface scattering, water and reflections, cloud and contact shadows, AOV and EXR output |
| Data | COG streaming, CRS helpers, LAZ/COPC/EPT point clouds, 3D Tiles, GeoJSON, CityJSON, on-demand sample datasets |
| Cartography | Raster and vector overlays, labels with halo and occlusion, graticules, Legend , ScaleBar , NorthArrow , MapPlate |
| Offscreen | Scene , Session , TerrainRenderer and TerrainRenderParams for headless and batch work |
| Output | PNG and PNG16, SVG and PDF vector export, scene bundles, notebook widgets | 
MapPlate composition, vector export and the building import pipelines are Pro
features; set a key with forge3d.set_license_key(...) to unlock them. 
Documentation 

Quickstart — install, first viewer session, first overlay, first notebook widget 
Feature Map — repo-wide overview of the supported workflows 
Tutorials — guided GIS and Python tracks 
Gallery — finished recipes at full resolution 
API Reference — the full public Python surface 
License 

The open-source core is released under Apache-2.0 OR MIT. Pro-gated features
require a commercial license key. 

About 
Rust‑first, cross‑platform wgpu/WebGPU renderer exposed to Python for fast, headless 3D rendering. Built in Rust, shipped as Python wheels. 
Topics 
python rust rust-lang vulkan vulkan-sdk webgpu 
Resources 
Readme 

Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
894 stars 
Watchers 
4 watching 
Forks 
87 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages