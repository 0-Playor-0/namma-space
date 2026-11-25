# Open issues

State on 18 Nov 2026, branch `main`. Everything below is either not done or done but not verified.

## Deployment
- **Production serves Round 2** from `main` (since 18 Nov): <https://namma-space-pearl.vercel.app>. Every push
  to `main` deploys production; other branches get previews behind team login.
- **Round 1 PDF links.** The submitted Round 1 PDFs link to files on `round1/viewer-pipeline` (e.g. `viewer/`,
  `docs/HANDOFF_UJESHA.md`) that Round 2 removed. They break once this branch is merged there; the HTML sources in
  `docs/submission/` now point at the Round 1 commit `d5aa11a` instead. Merge to the default branch only after
  Round 1 judging no longer needs those links, or keep `round1/viewer-pipeline` and merge elsewhere.

## Reconstruction
- **Kaggle path not run on a GPU.** `notebooks/kaggle_reconstruct.ipynb`, pycolmap-cuda12 and gsplat were tested on
  the CPU only (poses on the sample clip: 97/97 frames in 60 s; training loop with a stand-in rasteriser). Likely
  first failures, in order: pycolmap's CUDA libraries, gsplat's CUDA compile, the poses stage on GPU, T4 memory/time
  for 30k steps, splat-transform's WebGPU module. The ≤ 2 h (final) and ≤ 30 min (preview) targets are unmeasured.
- **Needle streaks.** gsplat training adds MCMC, scale/anisotropy regularisation and antialiasing against them;
  there is no before/after comparison yet. The live classroom is a Brush splat and still streaks near the camera.
- **No objective quality number.** Hold out every 8th frame and report PSNR/SSIM/LPIPS against the real frames.
- **Unfilmed areas smear** (doorway, ceiling, room edges): re-film using the coverage report (`work/<name>/coverage/RECAPTURE.txt`).
  The viewer hides splats centred outside the scene bounds (+0.3 m), not large splats inside the room.
- **Scale is estimated** from an assumed 1.45 m camera height (about ±15 %).
- **People in the classroom capture** were masked out of training (`dataset_masked`, 895 masks). Checked 18 Nov at
  four close-up spots where students sat (not the whole room): only faint coloured smears remain, no faces.
- **Hostel full-quality run** (handoff step 2.2) finished 20 Nov on the team laptop; not installed. Compared with the
  installed preview on 25 Nov (12 camera spots for the new one; only the start spot for the installed one):
  - The automatic scale was about 3.7x too small. `estimate_scale` takes the 3rd percentile of all points below the
    camera as the floor; here stray points far below the glossy floor won. The floor near the path is 0.78 units below the
    camera, so 1.45 m gives about 1.86 m/unit, not 0.507. Still an estimate: no distance has been measured on site.
  - `clean_splat` uses that scale, so its 0.35 m tube was about 1.3 m: it deleted 430,881 of 689,177 splats.
    `--metres-per-unit` does not reach `clean_splat`, and does not correct the floor height.
  - Rebuilt without retraining at 1.86 (`work/hostel_v2`, local): 533K splats, 9.5 MB, 55.3 m2 walkable. Lobby, doors and
    corridor are readable. Black patches remain on the ceiling and floor.
  - Camera poses are wrong in places despite 874/876 registered: a ~21 m jump at frame 623 (the walk back is placed as a
    second corridor) and the opening frames run off to one corner. Routes through those parts are not trustworthy.
  - The estimator is not fixed in the code yet; the re-filmed hostel could hit it too.
  - The smoke clip and the installed hostel have not been checked for the same scale error.

## Viewer and navigation
- **Zones and labels are not occluded** by the splat or furniture.
- **Classroom POIs**: Start, Window wall, Storage cubbies and Study desks (18 Nov), each placed from the capture's
  camera poses and checked in the viewer. The room has no board, and the video never films a door, so neither is
  tagged. A wall mirror and the open floor were tried and dropped: the splat is too blurry there to place them
  reliably.
- **One floor only**: no stairs, lifts or multi-storey routes.
- **Phones**: tested in Chrome's 390 px touch emulation only, not on a real iPhone or Android device; there is no
  virtual joystick (walking is Follow route).
- **Live Scan pairing** (phone camera → studio over WebRTC) is building blocks, not a complete capture workflow;
  its e2e tests need a real camera and fail in headless CI.

## Done since Round 1 (for reference)
Search with typo tolerance and walking distances; spatial index and in-world labels; POI editor; heap A*, snapping,
string-pulling; route ribbon, guidance, re-routing and Follow route; Go to view along the route; drag-to-look and
touch; bounds crop; the Linux/Kaggle pipeline; the blur filter that split poses into pieces.
