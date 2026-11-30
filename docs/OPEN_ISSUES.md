# Open issues

State on 18 Nov 2026, branch `main`. Everything below is either not done or done but not verified.

## Deployment
- **Production serves Round 2** from `main` (since 18 Nov): <https://namma-space-pearl.vercel.app>. Every push
  to `main` deploys production; other branches get previews behind team login.
- **Round 1 PDF links.** The submitted Round 1 PDFs link to files on `round1/viewer-pipeline` (e.g. `viewer/`,
  `docs/HANDOFF_UJESHA.md`) that Round 2 removed. They break once this branch is merged there; the HTML sources in
  `docs/submission/round1/` now point at the Round 1 commit `d5aa11a` instead. Merge to the default branch only after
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
- **Hostel re-run** (handoff step 2.2): `work/hostel_v4` installed as `scenes/hostel` on 27 Nov (listed in the switcher 28 Nov, unlisted again 30 Nov: open it with `?scene=hostel`; not yet approved by a walkthrough). Before and after on the same video: [HOSTEL_RERUN.md](HOSTEL_RERUN.md).
  - Best result so far is `work/hostel_v4` (local): trained only on the continuous part of the walk (files 00056–00685),
    454K splats, 8.8 MB, 44.0 m2 walkable. Lobby and corridors are sharp near the path.
  - The global solve placed the walk back 21 m off (now flagged by the `sfm_pose_jumps` check) and stretched the
    opening at the lift doors about 8x (not detected automatically). The slower incremental solve split into 10 pieces.
  - The automatic scale is still wrong on this video (glossy-floor reflections); v4 uses a hand-set 1.86 m/unit,
    marked estimated. Its 4.76 m room height says the scale or ceiling is still off: measure a distance on site.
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
