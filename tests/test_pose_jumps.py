from pathlib import Path

import checks  # noqa: E402  (conftest puts pipeline/ on sys.path)


def write_images_txt(path: Path, xs: list[float], order: list[int] | None = None) -> Path:
    # Identity rotation, so the camera centre is -t. Frame i (file 0000i.jpg) sits at x = xs[i - 1].
    lines = ["# header"]
    for image_id, i in enumerate(order or range(1, len(xs) + 1), 1):
        lines += [f"{image_id} 1 0 0 0 {-xs[i - 1]} 0 0 1 {i:05d}.jpg", ""]
    path.write_text("\n".join(lines) + "\n")
    return path


def test_continuous_walk_has_no_jumps(tmp_path):
    assert checks.pose_jumps(write_images_txt(tmp_path / "images.txt", [0.1 * i for i in range(50)])) == []


def test_jump_is_found_in_capture_order(tmp_path):
    xs = [0.1 * i for i in range(30)] + [20 + 0.1 * i for i in range(30)]
    # COLMAP image ids need not follow capture order; the file names do.
    order = list(range(60, 0, -1))
    jumps = checks.pose_jumps(write_images_txt(tmp_path / "images.txt", xs, order))
    assert [(j["from"], j["to"]) for j in jumps] == [("00030.jpg", "00031.jpg")]
    assert jumps[0]["step_x_median"] > 100
