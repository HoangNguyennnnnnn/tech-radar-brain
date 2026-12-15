---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20116
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Cone-LIO: Cone Casting for Dynamic Point Removal in LiDAR-Inertial Odometry in Urban Environments

> Nguồn: https://arxiv.org/abs/2612.20116 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20116v1 Announce Type: new 
Abstract: In this paper, we propose Cone-LIO, a LiDAR-Inertial Odometry (LIO) that is robust in dynamic urban environments, where conventional systems based on the static-environment assumption often fail. We detect and remove dynamic points before pose estimation to stabilize the system. A point is dynamic if it lies in a voxel previously observed as free, and a voxel's "free" status is determined by emitted LiDAR beams: if a LiDAR beam penetrates a voxel, we regard the voxel as free. We exploit the physical properties of LiDAR beams (e.g., divergence angle), casting LiDAR beam cones (i.e., Cone Casting) to identify more free voxels than Ray Casting, thus detecting and deleting more dynamic points, enabling more robust pose estimation. To run Cone Casting in real-time, we propose a novel Splatting-Casting-Splatting method. It first splats LiDAR elliptical hits to a virtual image plane to obtain cone footprints, then casts rays into the map, marks traversed coarse voxels and finally splats fine voxels in the coarse voxels to the same virtual image plane. Voxels that project inside the cone footprints and lie in front of the hit are regarded as free in the current LiDAR scan. We further propose Cone Inflation (i.e., inflating the LiDAR hit region) to protect static points from being falsely removed as dynamic, by exploiting information from the cone's geometry and the Voxel Map. Extensive experiments on three urban datasets with four LiDAR types show that Cone-LIO is among the most accurate of the compared LIO methods while running in real time. The code will be open-sourced at https://github.com/hku-mars/Cone-LIO.
