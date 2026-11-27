# Hostel re-run: before and after (same video)

All three runs use the same video (`VID20261115115755.mp4`, 5 min 16 s, 876 frames at 3 fps) on the team laptop
(RTX 5060 8 GB). None is installed or live yet. Checked 26–27 Nov 2026.

| | v1: full run (20 Nov) | v2: v1 rebuilt at the corrected scale | v4: trimmed to the consistent walk |
|---|---|---|---|
| Frames trained on | 874 | 874 (same training as v1) | 569 (files 00056–00685) |
| Camera path | One 21 m jump (00685 → 00690, 228x the median step); opening stretched | same as v1 | Continuous: largest step 8x the median |
| Pose outliers (bundle) | 75 | — | 0 |
| Scale (m per unit) | 0.507 (automatic, wrong) | 1.86 (set by hand) | 1.86 (set by hand, marked estimated) |
| Splats trained | 689,177 | 689,177 | 489,895 |
| Splats kept by cleaning | 243,630 (35 %) | 533K | 454,035 (93 %) |
| Web file | 5.7 MB | 9.5 MB | 8.8 MB |
| Walkable floor | 14.2 m², 8 pieces | 55.3 m², 8 pieces | 44.0 m², 7 pieces (spawn piece 43.9 m²) |
| How it looks | Recognisable but smeared | Lobby, pillars, doors, corridor readable; black patches | Lobby and both corridors sharp near the path; edges smear |

## What went wrong in v1, and why

1. **Scale.** `estimate_scale` takes the floor as the 3rd percentile of points below the camera. Reflections in the
   glossy floor sit far below the real floor, so the scale came out 3.7x too small. On the trimmed model it is still
   wrong (0.477), so the automatic estimate is not fixed. A hand-set scale now reaches cleaning and the floor finder
   (`51fafed`), and `--scale-estimated` keeps such a scale labelled "estimated" (`0cea2d6`).
2. **Cleaning.** At the wrong scale, the 0.35 m "floaters on the camera path" tube was about 1.3 m wide and deleted
   most of the scene. Cleaning now skips that step and warns when it would remove more than 30 % of the splats (`1a53adf`).
3. **Camera poses.** Two faults, both invisible to reprojection error, because each piece is self-consistent:
   - **Opening (files 00001–00055):** the phone slowly approaches two shiny lift doors (about 3 m of real movement,
     checked on the frames), but the solve stretched it to about 25 m. These frames had *more* matched points than
     the rest (2,807 per frame vs 465) and lower error (0.66 px vs 0.99 px), so a quality filter would have kept them.
   - **Walk back (from 00690):** after a 21 m jump the return walk is placed beside the start instead of retracing
     the corridor. The repetitive corridor gives the solver look-alike matches.

   The report now flags jumps like the second one (`sfm_pose_jumps`, `97f1396`). The stretched opening is not
   detected automatically; it was found by looking at the frames.

## Rejected: the slower (incremental) solve

Re-solving with COLMAP's incremental mapper split the video into 10 separate models (128, 138, 195, 11, 128, 38, 103,
86, 71 and 10 frames). The global solve kept 874 frames in one model. So the incremental mapper is not used as a
fallback.

## v4 limits (say these)

- **Only the outbound walk.** What is filmed only on the walk back is missing.
- **Scale is an estimate** (1.86 m/unit from the floor seen near the path). The bundle's room height comes out at
  4.76 m, which is too tall, so the scale or the ceiling estimate is off. Measure a distance on site (handoff step 5).
- **Walkable floor is a band about 1 m wide along the path.** The wider lobby floor is "unknown", so routes stay near
  where the phone went.
- **People:** two people filmed near the lobby door and bin are not visible in the splat. That was checked at that
  spot and at 12 camera positions along the walk, not everywhere.
- **Training wall time was 23.9 h** for 30k steps, against 44 min for v1. The thermal guard paused it 32 times
  (7.2 h in total, mostly for low RAM, down to 150 MB free). The rest of the slowdown is not explained; the laptop may
  have been under memory pressure or asleep.
