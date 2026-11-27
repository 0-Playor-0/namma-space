# Facts for the submission material

For whoever makes the screen recordings, demo video, PDF and abstract (`docs/HANDOFF_UJESHA.md`, step 7).
Checked 18 Nov 2026 against production and the scene files on `main`. The hostel rows were updated 27 Nov (branch `ujesha/finish-deploy`, not yet on `main`); they change again after Part B.

## Production

<https://namma-space-pearl.vercel.app>. It opens on the classroom.

Production check, 18 Nov:
- the asset checksums declared in every live scene manifest matched `main`;
- the classroom loads in about 15–20 s on a cold visit;
- the apartment deep link to the bathroom plotted a 4.4 m route, and Follow route walked it;
- the typo search "toilett" found Bathroom;
- no console errors.

## Scenes to show

| Scene | Deep link | What it is | Places | Scale | Walkable floor (grid) | Splat size |
|---|---|---|---|---|---|---|
| Classroom (default) | [`/?scene=classroom`](https://namma-space-pearl.vercel.app/?scene=classroom) | Our phone video, Gaussian splat (Brush) | Start, Window wall, Storage cubbies, Study desks | Estimated (assumed 1.45 m camera height, about ±15 %) | 34.9 m² | 23.1 MB |
| Apartment | [`/?scene=apartment`](https://namma-space-pearl.vercel.app/?scene=apartment) | Meta Eyeful Tower "apartment", an external benchmark dataset (MIT), Gaussian splat trained by us | Kitchen island, Bedroom doorway, Desk and monitors, Living room sofa, Cooker and microwave, Front door, Bathroom | Known (the dataset's metric poses) | 26.2 m² | 7.1 MB |
| Workshop room | [`/?scene=real-room`](https://namma-space-pearl.vercel.app/?scene=real-room) | Our 70 photos (40 registered by COLMAP). The splat is the sparse point cloud, not a trained splat. | Washbasin, Luggage corner, Workshop entrance | Not stated | 91.8 m² | 0.5 MB |
| Hostel | `/?scene=hostel` (not in the switcher yet) | Our phone video, full-quality run on the team laptop, trained on the continuous part of the walk (569 of 876 frames) | Start | Estimated (set by hand, 1.86 m per model unit; room height comes out too tall at 4.76 m) | 44.0 m² in 7 pieces, a band along the filmed path | 8.8 MB |

**Deep links:**
- `?scene=<name>&poi=<id>&route=1` opens a scene, selects a place and plots the route. For example:
  - [classroom → storage cubbies](https://namma-space-pearl.vercel.app/?scene=classroom&poi=storage-shelves&route=1)
  - [apartment → bathroom](https://namma-space-pearl.vercel.app/?scene=apartment&poi=bathroom&route=1)
- **Classroom place IDs:** `start`, `window-wall`, `storage-shelves`, `study-desks`.
- **Apartment place IDs:** `kitchen-island`, `bedroom-door`, `workstation`, `living-room`, `cooker`, `entrance`, `bathroom`.

The classroom places go live once branch `ujesha/finish-deploy` is merged into `main`. Until then the live classroom has only Start.

## Reconstruction numbers (our hardware)

| Run | Machine | Input | Camera poses | People masking | Training | Compress |
|---|---|---|---|---|---|---|
| Classroom (live) | Team laptop, RTX 5060 8 GB, COLMAP 4.2.1 + Brush 0.3.0 | 895 frames from the phone video; 97.5 % registered | 4.2 h | 9 min | 7.9 h (30k steps, up to 1.5M splats) | 54 s |
| Apartment (live) | Same laptop | 958 dataset photos at 1481×2243 | dataset's own poses | none | 8.4 h (30k steps) | — |
| Smoke test | Same laptop | `tests/sample_data/capture_short.mp4`, 97 frames, preview profile | 77 s | none | 166 s (7k steps) | 9 s; about 4.3 min in total |
| Hostel (not live) | Same laptop | 876 frames, 5 min 16 s video; 874 placed, but some poses are wrong | 25 min | 48 min | 44 min (30k steps) | 15 s |
| Hostel, trimmed (installed, not live) | Same laptop | 569 of those frames: the walk-back and the lift-door opening dropped (poses wrong) | reused | reused | 23.9 h wall clock (7.2 h paused by the thermal guard; see TRAINING.md) | 21 s |

The laptop runs the pipeline at low priority with a thermal guard, so these times are slower than an unthrottled run.

## Honest limitations (say these)

- **Blur away from the filmed path.** Areas the phone didn't film (ceiling, doorways, room edges) smear or streak.
- **Scale is estimated** for our own captures (about ±15 %); only the apartment's is known.
- **One floor only:** no stairs, lifts or multi-storey routes.
- **Phones:**
  - look-around, tap and Follow route work in Chrome's touch emulation;
  - not yet tested on a real iPhone or Android;
  - no virtual joystick.
- **Labels and zones aren't hidden behind furniture** (no occlusion).
- **People:** the classroom was filmed with students present. They were masked out of training. Close-ups show only faint coloured smears where people sat, with no faces (checked at four close-up spots on 18 Nov; not the whole room).
- **The workshop room isn't a trained splat,** and the hostel covers only the outbound walk, with an estimated scale. Present the classroom and the apartment as the main results.
- **Live Scan** (phone camera to the studio) works only on the dev server, as the tab says.
