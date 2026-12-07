# Gerbil — guide to the code

This guide explains **what the Python code of Gerbil says, what it does and how**, so that it can be read,
explained and changed. Part 1 gives the keys to read it; part 2 lists every function and class, file by
file and section by section, with its explanation and its line in the file. The processing itself (the
methods, the thresholds, the mathematics) is described step by step in `PSEUDOCODE.txt`; this guide
follows the code.

*This file is written by `docs/make_code_guide.py` from the code: run it again after a change.*

## Part 1 — How to read the code

### The files and how they talk to each other

```
gerbil_gui.pyw  (windows)  --runs-->  gerbil.py / gerbil_cli.exe  (engine, one photo after the other)
       |                                   |
       |  reads its printed lines          +--> outlined_result/ : PSD, TIFF, previews, report, review data
       |  ("[3/12] NAME: ok ...")          |
       +--> gerbil_plates.py (plates)      +--> reads gerbil_project.json, gerbil_scales.json,
       +--> gerbil_tools.py  (inventory)        gerbil_edits/, gerbil_profile.json next to the photos
```

- The **engine** (`gerbil.py`) can be used alone, from the command line: `py -3 gerbil.py FOLDER`. It knows
  nothing about the windows.
- The **interface** (`gerbil_gui.pyw`) does not process photos itself: it builds the command line from
  the options, starts the engine as a separate program (`subprocess`), reads the lines it prints to show
  the progress, and opens the windows (review, plates…). Some windows also use functions of the engine
  directly (`import gerbil`), for instance to read a photo or learn a scale.
- Everything the user decides is saved **next to the photos** in small JSON files (names, manual scales,
  corrections, profile), so that a later run, or a colleague, finds them again.

### The path of one photo (gerbil.py, `process_photo`)

1. `load_photo` — reads the file (JPEG, TIFF, PNG, RAW through `develop_raw`), turns it upright, keeps the
   EXIF and the colour profile.
2. A reduced copy (1500 px) is made for the analysis; `BackgroundModel` models the background colour.
3. **The scale**: a manual scale if one was given (`manual_scale`), else `detect_scale` (checkerboards,
   rulers through `detect_ruler`, dark backgrounds through `_scale_on_dark`), else a learned scale of the
   site profile (`detect_learned_scale`). The result is a `Scale`: px/cm, outline, straightened image.
4. **The cut-out**: `outline_object` (colour distance to the background, pieces sorted, labels and
   supports discarded, refined at full resolution), or the mask corrected by hand (`cutout_from_mask`).
5. `find_putty` flags (or removes) mounting putty.
6. `layout` builds the layers; `write_psd` and `write_tiff` write the files at the 1:1 resolution with
   their metadata (`make_xmp`: EXIF, IPTC); `control_image` the preview; `write_review` the data of the
   review window.
7. The row of the report is returned; `main` writes `outlined_report.csv` and the summary.

### Python notions used

- **Modules and `import`**: each file is a module; `import gerbil as g` gives access to its functions
  (`g.load_photo`). `from PIL import Image` takes one name from a library.
- **Functions** (`def name(arguments):`) take values and return a result (`return`). Their first string,
  between `\"\"\"`, is their *docstring*: the explanation shown in part 2.
- **Classes** (`class Name:`) group data and the functions that work on them (*methods*, whose first
  argument `self` is the object itself). Each window is a class (`ReviewWindow`, `PlatesWindow`…): its
  `__init__` builds the window, its methods react to the user.
- **`@dataclass`**: a class that is mostly a record of named values (`Scale`, `PlateSettings`, `Item`),
  written without boilerplate.
- **Dictionaries** `{"key": value}` hold settings, report rows, JSON files; **lists** `[a, b]` ordered
  values; **tuples** `(x, y)` fixed groups (coordinates, colours).
- **numpy arrays** hold images: `rgb[y, x]` is a pixel, `rgb.shape` is `(height, width, 3)`, values 0–255
  (`uint8`). Operations apply to all pixels at once (`rgb * 0.5`), without loops — that is what makes the
  processing fast. A **mask** is an array of `True` / `False` (or 0 / 255): `rgb[mask]` are the pixels
  of the object.
- **OpenCV** (`cv2`): image processing — resizing (`cv2.resize`), blurs, colour conversions (Lab),
  morphology (`cv2.erode` shrinks a mask, `cv2.dilate` grows it, `MORPH_OPEN` removes thin parts,
  `MORPH_CLOSE` fills thin gaps), connected components (separate pieces of a mask), contours.
- **Pillow** (`PIL`): reading and writing image files, drawing texts, ICC profiles.
- **Coordinates**: `x` to the right, `y` downwards, in pixels of the photo; on the plates, in millimetres
  of the page. Affine matrices `M` (2 × 3) turn coordinates of a straightened crop into coordinates of the
  photo (`apply_affine`).
- **Exceptions**: `try: … except OSError:` catches an error (a file that cannot be read) instead of
  stopping the program.
- **f-strings**: `f"{px_cm:.2f} px/cm"` writes values inside a text.
- **Parallel work**: the engine processes several photos at once in separate processes
  (`ProcessPoolExecutor`); the interface keeps responsive by doing long work in **threads**
  (`threading.Thread`) and by checking regularly with `after(ms, function)`.
- **tkinter** (the windows): widgets (`ttk.Button`, `tk.Canvas`…) are placed with `pack` or `grid`;
  `command=` and `bind("<Event>", function)` tie a click or a key to a method; variables
  (`tk.StringVar`) hold the value of a field; `mainloop()` waits for the events.

### Conventions

- Names and messages in English; constants in capitals at the top of their section (`LOW_T`,
  `LABEL_FILL`…), with a comment saying what they are.
- Comments explain *why* when it is not obvious; the docstrings say *what* and, briefly, *how*.
- Every change must leave the results already right identical (see `CONTRIBUTING.md`).

## Part 2 — Reference, file by file

- [gerbil.py](#gerbil-py) — The engine and the command line: everything that processes a photo.
- [gerbil_gui.pyw](#gerbil-gui-pyw) — The interface (windows) - it runs the engine as a separate program.
- [gerbil_plates.py](#gerbil-plates-py) — The plates: objects laid out at a chosen scale, written as SVG.
- [gerbil_tools.py](#gerbil-tools-py) — Inventory (CSV) and thumbnails.
- [gerbil_dng.py](#gerbil-dng-py) — RAW photos to DNG, with their metadata and new names (Adobe DNG Converter, ExifTool).
- [packaging/gerbil_setup.pyw](#packaging-gerbil-setup-pyw) — The installer (Gerbil_Setup.exe).
- [tests/synthetic.py](#tests-synthetic-py) — Synthetic photos for the automatic tests.
- [tests/test_gerbil.py](#tests-test-gerbil-py) — The automatic tests.


### gerbil.py

The engine and the command line: everything that processes a photo. (4596 lines.)

Gerbil - archaeological photo toolkit (formerly SherdCut): outlining of finds photographed with a scale, at their real size (1:1). © 2026 Eloïs CHARBONNEL Licence: GNU General Public License v3 or later (SPDX: GPL-3.0-or-later), see LICENSE. This program comes with ABSOLUTELY NO WARRANTY; it is free software, and you are welcome to redistribute it under the conditions of the licence.

For each photo NAME.JPG, in an "outlined_result" folder next to the photos:

      * NAME.JPG                        copy of the original photo;
      * NAME.psd                        layers "Original photo" (hidden), "Scale", "Object"
                                        (editable layer masks in Photoshop);
      * NAME_outlined.tif               outlined object;
      * NAME_outlined_scale.tif         object + scale;
      * to_control/NAME_to_control.jpg  control preview;
      * outlined_report.csv             one row per photo.
When something is doubtful, the output files get the "_to_be_verified" suffix.

The scale (1 cm squares, or a ruler graduated in millimetres; 5 or 10 cm) gives the real resolution of each photo. It is stored in the files: dropped into Illustrator, they show at 1:1.

Optional (--ai, needs onnxruntime): a second opinion by machine learning (IS-Net or BiRefNet) that may only remove background kept by the colour rule (perforations, gaps between sherds, halos), never add anything.

Usage:

      py gerbil.py FOLDER_OR_PHOTOS [...] [options]
      py gerbil.py --help
      (or the interface: Gerbil.bat / gerbil_gui.pyw)


#### Image and metadata loading

- **`Photo`** — class, line 79  
  A photo as the engine uses it: path, RGB pixels (upright), ICC profile, EXIF, shooting
  
  information (camera, lens, date) kept for the report and the metadata.

- **`_txt(v)`** — function, line 89  
  EXIF value as clean text: bytes decoded (Latin-1), trailing zeros and spaces removed.

- **`_rational(v)`** — function, line 98  
  EXIF number written as an XMP fraction ("1/125"), as XMP expects.

- **`_xmp_date(v)`** — function, line 107  
  EXIF date "2025:12:01 21:03:55" turned into the XMP form "2025-12-01T21:03:55".

- **`develop_raw(path, half)`** — function, line 115  
  RAW photo developed by LibRaw (rawpy): white balance of the camera, sRGB, 8 bits, turned upright (the interface develops it the same way, so that the coordinates match).

- **`load_photo(path)`** — function, line 126  
  Opens a photo as the engine needs it: RGB pixels (8 bits, turned upright by the EXIF orientation; RAW files developed by develop_raw), EXIF, ICC colour profile, and the shooting information kept for the report and the XMP. Returns a Photo.

- **`srgb_profile()`** — function, line 175  
  Standard sRGB colour profile (ICC), embedded when the photo has none.

- **`output_exif(exif, dpi)`** — function, line 180  
  Copy of the shooting metadata, updated for the outlined file.


#### Background model and "object / background" map

- **`to_lab(rgb)`** — function, line 204  
  RGB image -> CIELAB (L* 0-100, a* and b* around 0): colour differences in Lab match what the eye sees, which makes "different from the background" measurable.

- **`distance(lab, ref, l_weight)`** — function, line 213  
  Colour distance of every pixel to the background model (Lab), lightness weighted by l_weight (shadows change the lightness more than the colour).

- **`poly_terms(x, y, deg)`** — function, line 222  
  Terms x^i * y^j of a 2D polynomial of degree deg: the background model is such a polynomial fitted on the background, so that a lighting gradient is followed.

- **`BackgroundModel`** — class, line 228  
  Background colour (Lab) modelled by a polynomial in x, y (lighting gradient).

  - **`__init__(self, lab)`** — method, line 231  
    Fits the background colour of the photo: a polynomial surface per Lab channel, fitted by least squares on the pixels that look like background (iterated, the object and the scale left out); decides whether the background is dark.

  - **`evaluate(self, x0, y0, w, h, W, H, step)`** — method, line 261  
    Background colour over the area [x0, x0+w[ x [y0, y0+h[ of a W x H image.

- **`hysteresis(d, low, high)`** — function, line 271  
  Hysteresis threshold: keeps the regions above `low` that contain at least one pixel
  
  above `high` (a faint edge is kept when it belongs to a clear object).

- **`local_texture(L, k)`** — function, line 286  
  Local spread (standard deviation) of the lightness over k x k pixels: the grain of a surface.

- **`fill_holes(m, d, min_true_hole_area, keep_open)`** — function, line 292  
  Fills the holes of the mask (gloss reflections, light concretions), except true openings: holes large enough whose mean colour is the background colour (handle, perforation).

- **`cast_shadows(obj, lab, model)`** — function, line 325  
  Light background: the cast shadows kept by the colour rule (darker than the background by a
  
  shadow, of its colour, smooth, along the outline, fading into the background). Returns their mask, or None.

- **`disk(r)`** — function, line 375  
  Disc-shaped structuring element of radius r for the morphology (erosion, dilation...).


#### Scale detection and measurement (squares)

- **`scale_ink_classes(rgb, white)`** — function, line 385  
  Black and vivid red pixels (coloured squares of an archaeological scale).

- **`straighten(img, center, theta, size, interp)`** — function, line 395  
  Extracts a crop of size=(w, h) centred on `center`, rotated so that the direction `theta` (radians, image frame) becomes horizontal.

- **`apply_affine(M, pts)`** — function, line 408  
  Applies the 2 x 3 affine matrix M to points (N x 2): rotation / scale / translation.

- **`_runs(state)`** — function, line 414  
  Runs of equal values in a 1D array: [[value, start, end], ...] (reading the squares).

- **`_merge_runs(R)`** — function, line 422  
  Joins consecutive runs of the same value.

- **`_clean_runs(R, min_len)`** — function, line 433  
  Removes the shortest inner runs (noise, digits) until all are at least min_len long.

- **`_crossing(p, x, direction)`** — function, line 447  
  Sub-pixel position where the profile p crosses 0.5 near x (direction +1: rising to the right).

- **`analyze_pattern(crop, valid)`** — function, line 461  
  Analyses a crop where the scale is horizontal and centred. Returns the position of the printed face, the number of squares and their length. `valid`: pixels of the crop that come from inside the photo (None: all of them). Beyond the photo edge the straightening copies the edge pixels: nothing is read there, and a square cut by the edge is counted but left out of the measurement (n = complete squares, n_cut = cut ones).

- **`_inside(shape, M, crop_shape)`** — function, line 563  
  Pixels of a straightened crop that come from inside the photo; None when they all do.

- **`_fit_comb(xs, step, min_n, tol)`** — function, line 576  
  Fits a regular sequence x_k = a0 + step * k to the positions xs (common phase by circular mean, then least squares rejecting the residuals above tol x step). Returns (a0, step, k, res) for the kept positions, or None.

- **`analyze_comb(crop, valid)`** — function, line 601  
  Second reading of a checkerboard (crop where the scale is horizontal and centred), used only when analyze_pattern fails. Robust to digits printed inside the squares ("5", "10", "cm") and to any number of squares: the boundaries between squares are where the signed profile
  
          q(x) = ink(top row) - ink(bottom row)      (two rows), or 2 ink(row) - 1 (single row)
  changes sign between two plateaus (|q| > 0.3). A digit only lowers |q| inside its square: the sign, hence the boundaries, do not change. The boundaries are fitted by a regular comb x_k = a0 + square x k (as the ruler ticks), so that the square length is measured over the whole scale; the end squares (no sign change against the card or the background) are added when their sign continues the alternation. Same result fields as analyze_pattern.

- **`Scale`** — class, line 785  
  A scale found (or given): px/cm, number of squares, length, angle, outline in the photo (poly), enlarged zone (holder, putty), straightened crop and its matrix M, reading details (pattern), note, doubts and kind (checkerboard, ruler, manual, learned).

- **`_rect_axis(rect)`** — function, line 807  
  Angle of the long side of a rotated rectangle (radians, -pi/2..pi/2), and its long and short sides.

- **`_single_row_groups(ink)`** — function, line 821  
  Single-row scale: its black squares do not touch. Looks for solid blobs of the same size, aligned and evenly spaced. Returns lists of points.

- **`_card_side(crop, res)`** — function, line 864  
  Single-row scale ending with a white square: side where the card continues (-1 left, +1 right, 0 undecided). Each end is compared with the white of the inner white squares of the scale.

- **`_scale_on_dark(rgb, small, f, forced_cm)`** — function, line 899  
  Dark background (black velvet): the black squares merge with the background. The scale is looked for from its light squares: for each large, elongated group of light areas, everything outside the rectangle around it (and beyond the photo edge) is painted white, so that the scale looks as it does on a light background; then the usual detection runs (without the ruler).

- **`_glyph_vector(g)`** — function, line 991  
  Sign cropped to its box, scaled into GLYPH_SIZE x GLYPH_SIZE, centred, zero mean, unit norm.

- **`_glyph_templates_get()`** — function, line 1007  
  Templates of GLYPH_CHARS drawn with the fonts of Windows (empty list when none is found).

- **`digits_upside_down(crop, res)`** — function, line 1029  
  Is the scale of this straightened crop upside down, judging from the signs printed in its squares ("5", "10", "cm")? Each sign (dark ink in a light square, light ink in a dark or red one) is compared with templates of digits and of "c", "m" drawn with common fonts, as it is and turned over (180 degrees): the side that looks more like a printed character gets the vote of the sign, when the difference exceeds GLYPH_MARGIN. Returns True / False, or None when undecided (no clear sign, no font). Used on the final crop, once the red row is on top: on 1,265 scales of known orientation, no error (2 % undecided at a margin of 0.05, 0.08 is used).

- **`manual_scale_entry(path)`** — function, line 1077  
  Scale given by hand for this photo (interface: "Set scale…"), or None. The file MANUAL_SCALES, in the folder of the photo, maps a photo name to {"p1": [x, y], "p2": [x, y], "cm": length between the two points, "width_cm": width of the scale}; coordinates in pixels of the upright photo.

- **`manual_scale(rgb, entry)`** — function, line 1099  
  Scale from two points of known distance: px/cm = distance / length. The scale layer is a band of the given width around the segment, straightened like a detected scale; centimetre marks every cm.


#### Site profiles and learned scales

- **`find_profile(path, given)`** — function, line 1140  
  Profile of a photo: the file given (--profile), else PROFILE_FILE in the folder of the photo.

- **`load_profile(file)`** — function, line 1151  
  {"name", "background": "auto"|"light"|"dark", "learned_first": bool, "scales": [model...]}; models ready for matching (cached per process). A model: {"name", "cm", "width_cm", "px_cm", "image": PNG in base64}. learned_first: the learned scales are looked for before the usual detection (by default only when it fails or is doubtful: a learned 10 cm scale is also found inside a 20 cm one of the same make).

- **`learn_scale(rgb, entry, name)`** — function, line 1178  
  Model of a scale from two points of known distance on a photo (entry as manual_scale): the band of the scale between the two points, straightened, kept LEARN_LEN pixels long, and its px/cm.

- **`detect_learned_scale(rgb, models)`** — function, line 1192  
  Looks for the learned scales on the photo. Coarse: points matched between each model and the photo (SIFT), one position, size and angle agreed by RANSAC; fine: the model correlated with the photo (ECC, affine) refines the length to better than 0.1 % when it is the same physical scale. The best model (correlation) gives two points at its ends: the scale is then built as a manual one.

- **`detect_scale(rgb, small, f, forced_cm, dark, min_ratio, ruler, comb)`** — function, line 1249  
  comb: also try the second reading (analyze_comb) when the usual one finds nothing;
  
  "only": the second reading alone.


#### Graduated ruler (millimetre ticks on a light card)

- **`_thin_ticks(grey)`** — function, line 1409  
  Thin, elongated dark strokes (graduations): list of (cx, cy, theta, length).

- **`_tick_combs(ticks, long_ticks)`** — function, line 1429  
  Groups parallel strokes lying side by side and evenly spaced (graduations). long_ticks: grid cell sized on the longest strokes instead of the 95th percentile of all of them (long graduations among many short strokes of a sherd surface: neighbours further apart).

- **`_peaks(profile, step)`** — function, line 1510  
  Local maxima of a profile, at least 0.55 step apart, sub-pixel position.

- **`analyze_ruler(crop, step_estimate, robust)`** — function, line 1528  
  Straightened crop: horizontal ruler, vertical graduations.
  
  Returns the measurement (millimetre step, centimetre ticks) or None. robust (second pass): the band of the ticks is measured against the 90th percentile of the row densities instead of their maximum, and short dips are crossed (thick ticks hanging from the card edge: the top rows, darker, and a light line under the edge, would make the band a few rows).

- **`ruler_outline(crop, res)`** — function, line 1630  
  Edges of the ruler card (straightened crop, graduations at the top).

- **`detect_ruler(rgb, robust)`** — function, line 1691  
  Ruler graduated in millimetres: measures the millimetre step over the whole length.
  
  Returns a Scale, or None when no ruler is found. robust: second pass (thick, long ticks: _tick_combs(long_ticks) and analyze_ruler(robust)), used when the first one finds nothing.


#### Object outlining

- **`poly_mask(shape, poly, aa)`** — function, line 1766  
  Mask of a polygon (sub-pixel coordinates), anti-aliased or not.

- **`discard_labels(keep, lab, stats, f, scale, dark)`** — function, line 1774  
  Discards what is not an object (modifies `keep`):
  
        * what lies entirely on the other side of the scale from the main object
          (labels, notes placed under the ruler);
        * elements that are nowhere thicker than ~1.7 mm (felt-pen writing, printed lines
          of a bag, threads) or that are very long and narrow (lines);
        * small isolated elements, far from the object (thick letter on a label or a bag), except on a
          dark background (a dark letter does not stand out there: what does is a small sherd).
  Returns the outlines (image frame) of the small isolated elements discarded.

- **`translucent_supports(obj, d_small, dl_small, db_small, cm_small)`** — function, line 1827  
  Plexiglass (translucent) supports: regions whose colour stays close to the background colour (distance < SUPPORT_T, whereas the object differs clearly), at least 0.015 cm² in area, which stick out of the object (at least half of their perimeter on the background or an opening). A reflection of the background on a black gloss also has the background colour, but it runs along the object, it is clearly darker and of the same hue; a support is as light as the background, or whiter than it (lavender background). Returns their mask (low resolution) or None.

- **`colour_chart(lab, m, sector_px)`** — function, line 1863  
  Colour chart (Pantone colorimeter, ColorChecker...): its saturated pixels (chroma > CHART_CHROMA) cover at least CHART_HUES hue sectors of 30° (each one at least `sector_px` pixels, i.e. CHART_SECTOR), among the warm hues (red, orange, yellow, magenta), the greens and the blues alike. A ceramic, even glazed or painted, stays within a few neighbouring hues (2 sectors at most over 1763 photos, against 5 to 9 for the charts). Returns None (not a chart), "alone" (regular, convex outline: the chart only) or "attached" (irregular outline: the chart touches something else, e.g. the object).

- **`chart_disc(lab, m)`** — function, line 1884  
  Circle of a round colour chart (Pantone colorimeter) inside the mask m, fitted on its printed inks whose hue is foreign to ceramics (pinks, yellows, greens, blues: chroma > 40, hue outside 30-90°). Algebraic circle fit (x² + y² + Dx + Ey + F = 0, least squares), refitted on the points of the coloured ring; the inks must surround the centre (at least 20 of 36 sectors of 10°: under a warm light the yellow turns orange and joins the excluded hues) and the disc must be filled by the mask. Returns (cx, cy, r) in the frame of m, or None.

- **`remove_charts(obj, lab_small, bg_small, f, cm_small)`** — function, line 1915  
  Removes the colour charts from the analysis mask `obj` (in place): a chart alone is discarded whole; a round chart touching the object is cut out along its circle, together with its cast shadow (the chart is a thick disc). Shadow = pixels of the object having the colour of the background darkened (a* and b* of the background scaled by the lightness ratio, distance < SHADOW_T), within 1.6 radius, connected to the edge of the disc. Returns the outlines to show (image frame), the circles cut out (polygons, image frame, also applied at full resolution) and whether a chart touching the object could not be separated.

- **`label_card(lab_small, m, origin)`** — function, line 1990  
  Paper label on a dark background: white (L* >= LABEL_L), uncoloured (chroma <= LABEL_C) - or bluish (paper with optical brighteners: b* < 0, chroma <= LABEL_BLUE_C), or very bright (L* >= LABEL_BRIGHT_L, chroma <= LABEL_BRIGHT_C: pale yellow note) - and rectangular (it fills at least LABEL_FILL of its minimum-area rectangle). A pale sherd is warm (b* > 0), darker, or not that rectangular. Very rectangular (LABEL_SQUARE_FILL) and light (L* >= LABEL_SQUARE_L): a label of any colour (sticky note) - a broken sherd never fills its rectangle that much.

- **`written_card(lab_small, m, origin, size, bg)`** — function, line 2020  
  AI first, light background: a paper label or card, which the network takes for an object. It is light (CARD_L, or as light as the background bg = its median L*, a*, b*: CARD_BG_L) and uncoloured (CARD_C, in itself or compared with the background: coloured lighting), and either straight-sided and full (a blank card), or rather straight-sided with writing on it (dark ink strokes, CARD_INK). A white sherd is not straight-sided on its broken edges and bears no ink.

- **`straight_outline(m, origin, size)`** — function, line 2041  
  Share of the outline of a piece (away from the photo border) made of long straight sides parallel or perpendicular to its main direction: near 1 for a scale bar, a ruler, a label or a chart (even L-shaped), lower for a broken sherd, a coin or a tool. The outline is closed first, so that the ticks of a ruler or the squares of a scale make a straight side. Returns (that share, how much of its minimum-area rectangle the closed outline fills).

- **`printed_element(lab_small, m, origin, size)`** — function, line 2072  
  A scale bar, ruler, label or colour card, recognised without measuring it (no scale found): straight-sided, and the content of a print (see PRINT_*).

- **`split_labels(obj, lab_small, f)`** — function, line 2095  
  Dark background: a paper label touching an object by a narrow join (a corner, a point) forms
  
  one blob with it, neither label-coloured nor rectangular. Each blob that is not a label as a whole is cut at its narrow joins (opening, disc of 2 % of its size); a part that is a label is removed from the mask. Returns the mask and the outlines of the labels removed (photo coordinates).

- **`edge_at_half_contrast(m, d, depth)`** — function, line 2126  
  Dark background: the edge of a light object is a ramp several pixels wide (blur, shadow at its
  
  foot), and the threshold LOW_T keeps it almost down to the dark background (dark outline). In the outer band of the mask (depth pixels), the pixels whose distance to the background is under half that of the object nearby are removed, peeled from the outside only: the edge goes to the middle of the ramp. Dark areas inside the object (decoration) are not reached; where the object is hardly different from the background, LOW_T stays the threshold.

- **`outline_object(photo, small, f, background, scale, ai, ai_first)`** — function, line 2150  
  The cut-out of the object(s): first mask on the reduced photo (colour distance to the background, hysteresis, holes filled), sorting of the pieces (scale zone, labels, supports, colour charts, isolated elements), refinement at full resolution, edge softened. Returns the alpha mask and what was discarded (see PSEUDOCODE §10). ai_first (with the mask of the network): the first mask is what the network sees as objects instead of the colour distance - shadows, the border of the table and an object of the colour of the background are then told apart; the pieces are sorted the same way (a label is an object for the network) and the edge is still drawn at full resolution (see PSEUDOCODE §10b).


#### Colour: white balance and exposure from a white reference of the photo

- **`srgb_to_linear(v)`** — function, line 2438  
  sRGB values (0-1) to linear light.

- **`linear_to_srgb(v)`** — function, line 2444  
  Linear light (0-1) to sRGB values.

- **`chart_white(rgb, poly)`** — function, line 2450  
  The white patch of a colour chart made of flat patches (SpyderCheckr, ColorChecker, Farbkarte: a grid or a strip of colours with a white one), poly being its outline in the photo: among its flat, compact patches, the one whose weakest channel is the strongest - white is lighter than every colour, grey or pastel tint in its three channels, whatever the light. Returns its R, G, B in linear light, or None when the chart shows no such patches.

- **`white_reference(rgb, scale, cer, source, small, background)`** — function, line 2483  
  The white of the photo to balance the colours on, as the user chose it (source): its R, G, B in linear light, or None when the photo does not hold it.
  
        chart: the white of a colour chart found by the cut-out - the white centre of a round one
               (Archaeo Colorimeter: a disc whose centre is white), the white patch of one made of
               patches (chart_white) - the only reference made for this;
        scale: the white of the scale, the lightest part of its printed face (its white squares, or the
               paper of a ruler) - right when the scale is really white (some are cream);
        background: the background itself (the reduced photo `small`, its pixels close to the background
               model) - right on white paper, wrong on a coloured or a dark background.

- **`colour_correction(white, exposure)`** — function, line 2545  
  Gains of the three channels (linear light) that make the white reference neutral, its luminance kept - or brought to COLOUR_WHITE_Y with exposure. Returns (gains, exposure factor applied: 1 when none), or None when a gain of the balance would leave COLOUR_GAIN (reference coloured: not a white). An exposure beyond COLOUR_EXPOSURE is not applied (the balance alone is).

- **`apply_colour(rgb, gains)`** — function, line 2562  
  The photo with each channel multiplied by its gain in linear light (one table of 256 values per channel; what goes beyond white is clipped).

- **`find_putty(rgb, cer, px_cm)`** — function, line 2572  
  Looks for a visible support (mounting putty) attached to the object.
  
  A part of the outline is a candidate only if:
  
        * it separates from the rest at two concavities of the outline (straight cut between them);
        * it is clearly smoother than the object (texture < 50 %);
        * its colour differs (Delta E > 6), it is less saturated (chroma < 80 %) and lighter.
  The pixels stay in the PSD layer: only the layer mask changes. Returns (cer without the putty, removed polygons in image coordinates, area in cm²).


#### AI second opinion (optional, --ai): neural segmentation of the object

- **`ai_model_path(model)`** — function, line 2699  
  Model file, in the 'models' folder next to the script; downloaded the first time (checked with its MD5 sum).

- **`ai_providers(device, model)`** — function, line 2725  
  Graphics card when onnxruntime offers one (CUDA, or DirectML on Windows), else the processor. BiRefNet (1 GB) is too large for DirectML on an 8 GB card: it fails, or crawls in shared memory; BiRefNet-lite fails there too (tried on an RTX 4070 and on the integrated chip). They only use CUDA.

- **`_ai_open(model, providers, jobs)`** — function, line 2736  
  Opens an ONNX model with onnxruntime (graphics card or processor), threads shared by the photos processed in parallel.

- **`ai_mask(rgb, opts)`** — function, line 2749  
  Object probability (0-255, AI_SIZE x AI_SIZE) for the whole photo, as in rembg: photo resized to 1024 x 1024 (Lanczos), values divided by their maximum, centred and scaled (mean, standard deviation of the network), network, sigmoid (BiRefNet), stretched to 0-1. On a failure of the graphics card (lack of memory), the processor takes over.


#### One-click cut-out (review window): Segment Anything, MobileSAM version

- **`click_model_path(part, progress)`** — function, line 2790  
  File of the one-click model, in the 'models' folder; downloaded the first time (SHA-256 checked).

- **`ClickCutout`** — class, line 2813  
  Cut-out of the object the archaeologist clicks on. Segment Anything is told WHICH object to cut out (a click on it; a click with "remove" on what must not be kept): it no longer has to guess what is a sherd and what is a label, a shadow or the background, hence a more reliable result than the automatic way on difficult photos. Its own edge is coarse (it sees the photo at 1024 px): where the computed cut-out agrees with it, the edge of the computed cut-out is kept.

  - **`__init__(self, progress)`** — method, line 2820  
    Loads the two parts of MobileSAM (image encoder, mask decoder); downloads them the first time.

  - **`set_image(self, rgb)`** — method, line 2831  
    Encodes the photo once (about a second); the clicks are then instant.

  - **`mask(self, points, out_size)`** — method, line 2839  
    Mask (bool) of the object for points [(x, y, keep)] in photo pixels; out_size (h, w) of the mask, by default the photo's.

- **`click_refine(sam, computed, band)`** — function, line 2858  
  Edge of the clicked object: the computed cut-out where it agrees with Segment Anything (within
  
  `band` pixels of its edge), Segment Anything elsewhere (object missed by the computed cut-out).


#### Layers and compositing

- **`Layer`** — class, line 2881  
  One layer of the output files: name, position on the canvas, pixels, mask (or None),
  
  visible or hidden.

- **`extract(rgb, x0, y0, x1, y1)`** — function, line 2892  
  Crop, filled with white where the area goes beyond the image.

- **`composite(layers, W, H)`** — function, line 2902  
  Merges the visible layers (non-premultiplied rgb + alpha) over a transparent background.

- **`decontaminate_edge(rgb, mask, band)`** — function, line 2926  
  Dark background: the pixels of the edge (the half-transparent ones and the last `band` pixels
  
  inside) mix the colour of the object with the dark background: a thin dark line around the sherd, whatever the cut-out. Their colour is replaced by the colour of the object just inside (normalised Gaussian average of the inner pixels), where it is lighter - the outline (mask) is not changed.

- **`layout(photo, cer, scale, opts)`** — function, line 2956  
  Builds the layers of the output files: the object with its mask, the scale (straightened under the object, or where it was photographed), the whole photo (hidden layer); sizes of the canvas with the margins. Returns the layers of the PSD and those of the TIFF alone.


#### PSD writing (layers, layer masks, resolution, ICC profile, EXIF)

- **`_packbits_block(a)`** — function, line 3041  
  PackBits compression (the RLE of Photoshop) of a block of rows, vectorised with numpy.

- **`packbits(a, block)`** — function, line 3081  
  PackBits compression of a whole channel, block by block; returns the row lengths and data.

- **`rle_channel(a)`** — function, line 3092  
  A channel as Photoshop stores it: compression flag 1 (RLE), row lengths, data.

- **`_pascal(b, multiple)`** — function, line 3098  
  Pascal string (length byte + text), padded, as in the PSD format.

- **`_resource(rid, data)`** — function, line 3104  
  PSD image resource block ("8BIM", id, data padded to an even length).

- **`_unicode(s)`** — function, line 3110  
  Unicode string of the PSD format (length + UTF-16 big-endian).

- **`_xml(s)`** — function, line 3115  
  Escapes &, < and > for XML.

- **`iptc_values(pr, values, name)`** — function, line 3149  
  IPTC fields of a photo: the mapping of the project (else DEFAULT_IPTC) filled with its values.

- **`source_iptc(path)`** — function, line 3196  
  The IPTC fields already in a photo (from Bridge, Lightroom, the camera): its XMP sidecar (NAME.xmp or NAME.EXT.xmp) when there is one, else the XMP packet inside the file. {key of IPTC_TARGETS: value} (lists for keywords and creator); {} when there is none or it cannot be read.

- **`_iptc_prop(prop, kind, value)`** — function, line 3246  
  One XMP property as RDF: plain text, one-language alternative (Alt) or list (Bag/Seq).

- **`make_xmp(description, fields, meta, title, iptc, packet)`** — function, line 3256  
  XMP packet: description of the scale + shooting information of the original photo + information of
  
  the project (title = output name; each field as gerbil:Name, and all of them as keywords) + the IPTC fields of the project (iptc_values), which take precedence. packet=False: no xpacket wrapper (sidecar .xmp file).

- **`embed_xmp_jpeg(path, xmp)`** — function, line 3309  
  Puts the XMP packet into a JPEG file without touching the image: the APP1 XMP segment is replaced or added after the EXIF / JFIF segments. False when the file is not a plain JPEG.

- **`write_sidecar(photo_path, xmp, folder)`** — function, line 3336  
  NAME.xmp beside a photo (Bridge, Lightroom, darktable read it, above all for RAW files). A sidecar written by another program (Lightroom: develop settings) is never replaced. Returns the path or None.

- **`write_psd(path, W, H, layers, comp_rgb, comp_a, dpi, icc, exif, xmp)`** — function, line 3352  
  Writes the layered Photoshop file byte by byte: header, resolution in cm, ICC profile, EXIF and XMP, layers with their masks (PackBits), flattened image. See PSEUDOCODE §13.


#### TIFF writing

- **`write_tiff(path, rgb, a, dpi, icc, xmp, fields, description, background, compression)`** — function, line 3437  
  Writes a TIFF (transparent or on white, LZW / ZIP / none) at the 1:1 resolution, with the ICC profile, the XMP and the main text tags.


#### Control preview

- **`font(size)`** — function, line 3467  
  A TrueType font for the texts of the control preview (Arial, Segoe UI, DejaVu...).

- **`control_image(path, photo, cer, scale, text_lines)`** — function, line 3477  
  The control preview (to_control): reduced photo, outline of the cut-out in green, scale in magenta with its marks, what was discarded in red, removed by the AI in cyan, and the main information written on top.


#### Processing of one photo

- **`cased(path, case)`** — function, line 3565  
  The path with its extension in lowercase ("lower") or in capitals ("upper"); any other value leaves it as it is. Setting "ext_case" of the project (batch renaming).

- **`true_case(path)`** — function, line 3574  
  Windows keeps the former spelling of a file rewritten under a name that differs only by its case (NAME.TIF written over NAME.tif stays NAME.tif): the file is renamed to the spelling asked for.

- **`output_paths(folder, base, doubtful, case)`** — function, line 3585  
  Paths of the files of a photo (PSD, TIFF, preview), with _to_be_verified when doubtful; case: extensions in lowercase (the usual ones) or in capitals (see cased).

- **`remove_stale(folder, base, written, case)`** — function, line 3597  
  After a new run, deletes the obsolete variant (with / without "_to_be_verified") of the files that have just been rewritten.

- **`copy_original(path, folder, case)`** — function, line 3608  
  Copy of the original photo in the result folder (its extension in the case asked for, see cased); returns its path (None: same file).


#### Project: fields, naming template, naming rule, values of the photos (gerbil_project.json)

- **`load_project(folder)`** — function, line 3638  
  Project of a folder of photos, or None. Keys: fields (key, label, required, choices), template (e.g. "{site}_{us}_{number}"; empty: the names of the photos are kept), rule (regular expression the output names must match; empty: none), common (values of all the photos), photos (name -> values). The interface can also give the batch renamings it holds without writing them next to the photos: GERBIL_PROJECTS = a JSON file {folder: project}, read first.

- **`photo_values(project, name)`** — function, line 3675  
  Values of a photo: those common to the project, completed / replaced by its own.

- **`first_item(value)`** — function, line 3683  
  Of several values separated by ';' (B27 ; B20 ; R3), the one with the smallest number among those of the same kind as the first one, the letters before the number (B20); the first one when none has a number.

- **`template_text(template, vals)`** — function, line 3696  
  A template filled with values: {field} = its value, {field|first} = the value with the smallest
  
  number among several (first_item).

- **`project_name(project, name)`** — function, line 3705  
  Output name (without extension) built from the template, or None (template empty or giving nothing). Forbidden characters and spaces become "_" (accents are taken off when the project asks for names without accents, "ascii_names"); the separators left by empty fields are merged ("{site}_{us}_{number}" without US: "QSR25_12"); {field|first}: of several values, the one with the smallest number.

- **`ascii_name(text)`** — function, line 3722  
  A name without accents or other letters outside plain ASCII: é -> e, œ -> oe, ß -> ss; what has no plain form becomes "_" (archives often refuse anything else in file names).

- **`rule_regex(rule)`** — function, line 3732  
  The naming rule as PowerShell's -match reads it: .NET regular expression, case-insensitive, found anywhere in the name unless anchored with ^ and $. .NET named groups (?<name>...) are accepted, and (?-i) at the start makes the rule case-sensitive (as in PowerShell).

- **`value_problems(field, value)`** — function, line 3742  
  What is wrong with the value of a field, as its "check" says: {"item": regex} for each of several values separated by ';' (B20 ; B27), {"value": regex} for the whole text, "help" = how to write it. Returns a list of messages (empty: right).

- **`project_checks(project, name, out_name)`** — function, line 3763  
  Reasons for doubt about the information of a photo: required fields empty, values not written as the field asks (value_problems), name off the rule.

- **`dng_info(path)`** — function, line 3787  
  Of a DNG: (lossy, date taken). Lossy: its full-size image is stored with lossy compression (34892, as
  
  the "lossy" option of Adobe DNG Converter), the raw data are not kept. (False, "") when it cannot be read.

- **`lossy_twins(files)`** — function, line 3831  
  The lossy DNG of the list whose photo (same date taken, same folder) is also there in a DNG without loss: they bring nothing more and their names would push the view numbers of the others.

- **`plan_names(tasks)`** — function, line 3846  
  Output name and information of every photo, decided before the processing: two photos of the same result folder cannot get the same name (a suffix _2, _3... is added, with a doubt).


#### Review window: data written for it, corrections read back

- **`edits_entry(path)`** — function, line 3906  
  Corrections made by hand for this photo: (mask or None, angle in degrees). The mask (full photo, 0 / 255) replaces the computed cut-out; the angle turns the object (counterclockwise).

- **`cutout_from_mask(mask, cer)`** — function, line 3929  
  Cut-out from a mask corrected by hand (photo size): same softened edge as outline_object (Gaussian blur 0.8 px of the 0 / 255 mask). The other fields of `cer` are kept (or emptied).

- **`write_review(out_dir, path, shape, cer, scale, status, doubts, angle, output)`** — function, line 3953  
  Mask (photo size) and scale outline of the photo, for the review window of the interface.

- **`rotated_object(rgb, cer, border, angle)`** — function, line 3973  
  The object turned by `angle` degrees (counterclockwise, as decided in the review window): pixels (bicubic) and layer mask (bilinear) resampled once. Returns rgb, mask (with `border` around the object), and the width and height of the turned object.

- **`process_photo(path, opts, out_dir, plan)`** — function, line 3999  
  plan: output name, doubts and information of the photo decided by plan_names (project).

- **`_init_worker()`** — function, line 4208  
  Each worker process limits OpenCV to 2 threads (photos are already processed in parallel).

- **`list_photos(inputs)`** — function, line 4217  
  Photos of the folders / files given. Gerbil's own results (NAME_outlined.tif, _to_control.jpg…) lying among the photos (result folder = photo folder) are left out: never processed again.

- **`_HelpFormatter`** — class, line 4239  
  Shows the default value only when it is meaningful.

  - **`_get_help_string(self, action)`** — method, line 4242  
    Help of an option: its default value shown only when it means
    
    something.

- **`main(argv)`** — function, line 4250  
  Command line: --dng hands the photos to the conversion of RAW photos to DNG (gerbil_dng), anything else
  
  to the processing of the photos (_main).

- **`_main(argv)`** — function, line 4259  
  Command line: reads the options, lists the photos, plans their output names (batch
  
  renaming), processes them in parallel (process_photo), writes the report and prints the summary of the problems.

- **`previous_output(path, out_dir)`** — function, line 4414  
  Output name the photo had at its previous run (review data), or None.

- **`remove_renamed(tasks, plan, previous)`** — function, line 4424  
  Files of a photo written under a former output name (the project name changed): removed, unless another photo now uses that name.

- **`read_report(report)`** — function, line 4443  
  Rows of a report, by photo name ({} when there is none).

- **`refresh_naming(tasks)`** — function, line 4453  
  After a change of the batch renaming, without processing the photos again: the doubts that come from the names (required field, naming rule, extension, name used twice) are worked out again for the photos already processed. Their files get or lose _to_be_verified and take the extension case of the project; the report and the review data follow. A photo whose output name or information changed is left as it is: it has to be processed again (its files hold the former ones). tasks: (photo, result folder). Returns (rows changed, photos to process again). The text drawn on the control preview is not redrawn.

- **`write_report(report, rows)`** — function, line 4511  
  CSV report (Excel: ";" separator, decimal comma). Rows already present for other photos are kept: the script can be run again on a few photos. The fields of the project come after the usual columns.

- **`print_summary(rows)`** — function, line 4538  
  What needs checking, grouped by problem, with the photos concerned (a photo may appear under several problems).

- **`print_row(row, i, n)`** — function, line 4562  
  One line of progress for a photo: [i/n] name: status (scale, time) | doubts and notes.

- **`_own_console()`** — function, line 4571  
  True when the program has a visible console to itself: .exe double-clicked, or folders dropped on it (not when the interface runs it, with its output redirected).


### gerbil_gui.pyw

The interface (windows) - it runs the engine as a separate program. (6484 lines.)

Gerbil - archaeological photo toolkit (formerly SherdCut): graphical interface of gerbil.py © 2026 Eloïs CHARBONNEL Licence: GNU General Public License v3 or later (SPDX: GPL-3.0-or-later), see LICENSE. This program comes with ABSOLUTELY NO WARRANTY; it is free software, and you are welcome to redistribute it under the conditions of the licence.

Choose the photos (folders or files) and the options, then "Run": the script runs in the background and each processed photo shows up in the log. Double-click this file to open it; folders or photos dropped on it are added to the list.

Missing Python packages (numpy, OpenCV, Pillow, rawpy) are detected and can be installed from the window. Console use (Install.bat):  py -3 gerbil_gui.pyw --install   (or --check: exit code 1 if missing)

- **`open_photo_image(path, small)`** — function, line 48  
  The photo upright, as the engine sees it (RAW: developed by rawpy the same way; small: half size, for previews). Returns a PIL image in RGB.

- **`use_theme(ink, dark)`** — function, line 107  
  Sets the colours of the interface: an ink (green or violet), light or dark. The windows built after take them.

- **`load_fonts(root)`** — function, line 128  
  The fonts of the interface: those shipped in the fonts folder (loaded for this program only), else
  
  the closest ones installed (Garamond, Cambria, Georgia, Courier New).

- **`system_lang()`** — function, line 152  
  fr when Windows (or the locale) is in French, else en.

- **`T(fr, en)`** — function, line 164  
  The text in the language of the interface.

- **`tr(en)`** — function, line 175  
  An English text of the windows, in French when the interface is in French (gerbil_lang_fr.py).

- **`choice_text(key, value)`** — function, line 231  
  A choice of a setting in plain words, in the language of the interface (else the value itself).

- **`option_value(key, v)`** — function, line 242  
  A setting in a comparable form (the fields give text).

- **`help_text(key)`** — function, line 298  
  Help bubble of a setting, in the language of the interface.

- **`scale_text(s)`** — function, line 303  
  The scale part of an engine line ('checkerboard 10 cm, 100.00 px/cm, 1.3 s') in a few words; for a DNG conversion, what became of the DNG.

- **`share_columns(tree, shares)`** — function, line 369  
  Columns of a table kept in proportion to its width (shares: column -> part of the width; the last column of the table takes what is left), so that the notes stay visible.

- **`doubt_text(s)`** — function, line 383  
  A doubt or a note of the engine in a few words, in the language of the interface; the field and the value concerned kept when the engine gives them ('Valeur mal écrite : Context (SU) SU8200').

- **`python_exe()`** — function, line 455  
  Console Python of the running installation (the GUI itself may run under pythonw).

- **`missing_packages()`** — function, line 461  
  Python packages still to install (none in the .exe version, where all is inside).

- **`has_ai()`** — function, line 469  
  True when onnxruntime (which runs the networks of machine learning) is available.

- **`pip_command(packages)`** — function, line 477  
  Command that installs packages with pip, for the Python found.

- **`imports_ok(modules)`** — function, line 482  
  Checked in a new process: a package just installed in the user folder is seen there.

- **`console_install()`** — function, line 489  
  Install.bat: installs what is missing, in the Python running this file.

- **`count_photos(folder)`** — function, line 523  
  Number of photos (known extensions) in a folder.

- **`load_settings()`** — function, line 531  
  Settings of the interface (~/.gerbil.json, or the files of older names), with the defaults for what is missing.

- **`Tooltip`** — class, line 549  
  Help text shown when the mouse rests on a widget. It goes away when the mouse leaves the widget (checked every 250 ms: a drop-down list or a window opened meanwhile can swallow the "leave" event), on a click, and after 8 s at most; one bubble at a time.

  - **`__init__(self, widget, text)`** — method, line 556  
    Ties the bubble to the widget: shown when the mouse rests on it, hidden on leave,
    
    click, focus lost or destruction.

  - **`_schedule(self, _)`** — method, line 566  
    The mouse enters: the bubble is shown after 450 ms.

  - **`_pointer_inside(self)`** — method, line 571  
    True when the mouse pointer is over the widget (or one of its children).

  - **`_show(self)`** — method, line 584  
    Shows the bubble under the widget, if the mouse is still there; one bubble at a time.

  - **`_watch(self)`** — method, line 602  
    Every 250 ms: hides the bubble when the mouse has left, or after 8 s.

  - **`_hide(self, _)`** — method, line 610  
    Hides the bubble and cancels what was planned.

- **`ScaleWindow`** — class, line 636  
  Manual scale of one photo: two points of known distance, clicked on the photo (upright as the
  
  engine sees it). Saved in MANUAL_SCALES next to the photo; the engine then uses it instead of looking for the scale.

  - **`__init__(self, app, path, seq, on_saved, learn, free)`** — method, line 643  
    seq: series of photos corrected one after the other (see App.scale_series), or None.
    
    on_saved: called after saving instead of offering to process the photo (review window).
    
    learn: called with the two points instead of saving a manual scale (site profile: learn a scale).
    
    free: photo of the free plates (field photo): any known length, no printed scale to describe.

  - **`fit(self)`** — method, line 726  
    Whole photo in the window.

  - **`to_screen(self, x, y)`** — method, line 734  
    Photo pixel -> window position (zoom and offset of the view).

  - **`to_image(self, sx, sy)`** — method, line 738  
    Window position -> photo pixel.

  - **`redraw(self)`** — method, line 742  
    Draws the visible part of the photo, the two points, the line between them and the band of the scale.

  - **`values(self)`** — method, line 783  
    (px/cm, width cm) from the two points and the entries; px/cm None when not computable.

  - **`update_readout(self)`** — method, line 794  
    Text under the fields: distance in pixels, px/cm and ppi.

  - **`press(self, e)`** — method, line 804  
    Click: grabs a point near the click, or places a new point.

  - **`move(self, e)`** — method, line 817  
    Drag: moves the grabbed point.

  - **`pan_move(self, e)`** — method, line 824  
    Right button held: moves the view.

  - **`wheel(self, e)`** — method, line 831  
    Wheel: zoom on the point under the mouse.

  - **`_load(self)`** — method, line 838  
    Manual scales of the folder (gerbil_scales.json).

  - **`_write(self, data)`** — method, line 847  
    Writes the manual scales (aside, then swapped); the file of the old name goes.

  - **`save(self)`** — method, line 856  
    Saves the scale of the photo (or gives it to the profile when learning), then next photo of the series or offer to process it again.

  - **`skip(self)`** — method, line 894  
    Series: leaves this photo without a scale and goes to the next one.

  - **`close(self)`** — method, line 899  
    Close (single photo) or Stop (series: the photos already set may then be processed).

  - **`remove(self)`** — method, line 906  
    Removes the manual scale of the photo (the detection is used again).

- **`held_key(folder)`** — function, line 943  
  (small helper: see the code)

- **`project_known(folder)`** — function, line 947  
  A batch renaming exists for this folder: its gerbil_project.json (made by earlier versions, or by a cut-out), or one kept in memory.

- **`hold_project(folder, pr)`** — function, line 953  
  Keeps a batch renaming in memory, and gives all of them to the engine (GERBIL_PROJECTS, read by gerbil.load_project before any gerbil_project.json).

- **`load_project_file(folder)`** — function, line 965  
  Project of a folder (dict), a new one if there is none; None if the file cannot be read. The file next to the photos when there is one, else the one kept in memory.

- **`save_project_file(folder, pr, write)`** — function, line 986  
  Saves a batch renaming: into gerbil_project.json when the folder has one (earlier versions) or when
  
  asked (a cut-out: its results and plates read it), else kept in memory only - a conversion writes everything into the DNG files. (written aside, then swapped: never half-written)

- **`project_values(pr, name)`** — function, line 1000  
  Values of a photo: the common ones, replaced by its own.

- **`first_item(value)`** — function, line 1007  
  Of several values separated by ';' (B27 ; B20 ; R3), the one with the smallest number among those of the same kind as the first one (B20) - as gerbil.py: first_item.

- **`field_problems(field, value)`** — function, line 1019  
  What is wrong with the value of a field, as its "check" says (as gerbil.py: value_problems).

- **`project_output_name(pr, name)`** — function, line 1037  
  Output name of a photo (as gerbil.py: project_name), or its own name without a template.

- **`rule_regex(rule)`** — function, line 1054  
  The naming rule as PowerShell's -match reads it: .NET regular expression, case-insensitive, found anywhere in the name unless anchored with ^ and $. .NET named groups (?<name>...) are accepted, and (?-i) at the start makes the rule case-sensitive (as in PowerShell).

- **`ps_escape(text)`** — function, line 1074  
  Text taken literally in a .NET / PowerShell regular expression (as [regex]::Escape).

- **`build_rule(pieces, starts, max_len)`** — function, line 1079  
  PowerShell rule made of look-aheads (each one tests the whole name), e.g. (?-i)^(?!.*[a-z])(?=QSR25)(?=.{1,40}$): case-sensitive when a piece needs it.

- **`read_table(path)`** — function, line 1093  
  Rows (lists of strings) of a CSV file or of the first sheet of an Excel .xlsx file.

- **`FieldDialog`** — class, line 1147  
  Adds or edits a field of the project: label, key (name used in the template), required, choices.

  - **`__init__(self, parent, field)`** — method, line 1150  
    Small window to create or edit a field: label, key, required, choices.

  - **`ok(self)`** — method, line 1180  
    Checks and returns the field (key made of letters, digits and _).

- **`ProjectWindow`** — class, line 1195  
  Project of a folder of photos (gerbil_project.json next to them): fields, name template, naming rule, values common to all the photos, and a table with one row per photo (double-click a cell to edit it; several rows selected: "Set for selected", "Number the selected"); import of a CSV / Excel inventory. The output files of the photos take the names built from the template (the photos keep theirs).

  - **`__init__(self, app, folder, select, only)`** — method, line 1201  
    The batch renaming window: fields, template, naming rule with its helper,
    
    common values, table of the photos with preview, buttons. A folder without a batch renaming starts from the model of the profile chosen, when it holds one (fields with their meaning, IPTC fields, keywords, name template). select: a photo to select. only: the names of the photos to show (those chosen in step 01), None for the whole folder; the values of the others stay in the project.

  - **`keyword_field(self)`** — method, line 1489  
    The field holding keywords ticked in a tree (profile), or None.

  - **`problems(self, name)`** — method, line 1493  
    What is wrong with the values of a photo (empty required fields, values not written as asked).

  - **`keywords(self, rows)`** — method, line 1501  
    The keyword lists of the profile as a tree to tick, for the photos selected (or given).

  - **`fields(self)`** — method, line 1592  
    Fields of the project.

  - **`rebuild(self)`** — method, line 1596  
    Fields changed: tokens, common values and columns of the table drawn again.

  - **`toggle_all(self)`** — method, line 1637  
    The whole folder, or only the photos chosen in step 01.

  - **`fill(self)`** — method, line 1642  
    Fills the table: one row per photo, its values and its output name.

  - **`update_preview(self)`** — method, line 1657  
    Example of output name, and warning when names are used twice.

  - **`changes(self)`** — method, line 1671  
    The template changed: output names computed again.

  - **`set_common(self, key, value)`** — method, line 1680  
    Sets a value common to all the photos.

  - **`headings(self)`** — method, line 1691  
    Column titles; a value common to all the photos is given in the title (the cells hold the values of each photo, which replace it).

  - **`set_value(self, name, key, value)`** — method, line 1702  
    Sets the value of a field for one photo (table and project).

  - **`toggle_helper(self)`** — method, line 1718  
    Opens or folds the rule helper.

  - **`fit_head(self)`** — method, line 1728  
    The upper part (fields, common values) back to the height it asks for, after it changed.

  - **`toggle_big_table(self)`** — method, line 1734  
    The table over the whole height of the window, or the fields and common values back above it.

  - **`ascii_changed(self)`** — method, line 1743  
    "Names without accents" ticked or not: the output names computed again.

  - **`ext_changed(self)`** — method, line 1751  
    "Extension in lowercase" ticked or not.

  - **`case_changed(self)`** — method, line 1757  
    Extension case of the files written chosen.

  - **`ext_feedback(self)`** — method, line 1763  
    Number of photos whose extension has capitals.

  - **`helper_changed(self)`** — method, line 1774  
    Ticked pieces -> rule written in the rule field (it can still be edited by hand).

  - **`rule_feedback(self)`** — method, line 1783  
    The rule as a PowerShell line, and the result for the name to test (or the first output name).

  - **`show_thumb(self)`** — method, line 1799  
    Small view of the photo of the selected row (the first one).

  - **`render_thumb(self)`** — method, line 1821  
    The preview fitted to the space it has (it follows the bar between table and preview).

  - **`after_resize(self)`** — method, line 1835  
    Preview redrawn a moment after the window is resized.

  - **`open_photo(self)`** — method, line 1841  
    Opens the selected photo in the Windows viewer.

  - **`select_all(self)`** — method, line 1847  
    Selects all the rows (Ctrl+A).

  - **`cell_clicked(self, e)`** — method, line 1851  
    Click in the table: the cell becomes the active one (fill handle).

  - **`place_handle(self)`** — method, line 1859  
    The small square at the bottom right corner of the active cell (fill handle, as in Excel).

  - **`fill_start(self, e)`** — method, line 1874  
    The fill handle is grabbed (Ctrl: numbering).

  - **`fill_move(self, e)`** — method, line 1878  
    Dragging the fill handle: rows covered, table scrolled at its edges.

  - **`fill_end(self, e)`** — method, line 1895  
    Handle released: the value copied (or numbered) into the rows covered.

  - **`fill_down(self)`** — method, line 1913  
    Ctrl+D: the values of the first selected row copied to the other selected rows (the active column only when a cell is active, else all the fields).

  - **`edit_cell(self, e)`** — method, line 1929  
    Double-click: edits the cell in place (entry or list of choices).

  - **`_ask_field(self, title, with_value, with_start)`** — method, line 1958  
    Small dialog: a field, and a value (or a start number and a step).

  - **`set_selected(self)`** — method, line 1995  
    Same value for the selected photos.

  - **`number_selected(self)`** — method, line 2007  
    Numbers the selected photos (start, step, zeros).

  - **`add_field(self)`** — method, line 2026  
    Adds a field.

  - **`_pick_field(self, title)`** — method, line 2037  
    Asks which field to act on.

  - **`edit_field(self)`** — method, line 2042  
    Edits a field (its values follow a key change).

  - **`remove_field(self)`** — method, line 2058  
    Removes a field and its values.

  - **`import_table(self)`** — method, line 2069  
    Imports values from a CSV or Excel inventory: matched with the photos by name, columns matched with the fields.

  - **`save(self, run)`** — method, line 2123  
    Checks the rule and saves gerbil_project.json (then processes, if asked).

  - **`close(self)`** — method, line 2150  
    Closes, offering to save the changes.

- **`ReviewWindow`** — class, line 2165  
  Review and correction of the cut-outs, photo by photo (doubtful ones first): the photo with the outline of the cut-out (green) and of the scale (magenta); erase / add brushes, removal of a whole piece by a click, undo; orientation of the object (a line along its rim, or quarter turns); access to the manual scale. The corrections are saved next to the photos (EDITS_DIR), so that a later run keeps them; the corrected photos are then processed again.

  - **`__init__(self, app, items)`** — method, line 2176  
    The review window: list of photos, view, tools, orientation, information,
    
    buttons; keyboard and mouse bindings.

  - **`goto(self, i)`** — method, line 2283  
    Shows photo i: its cut-out (or the corrections saved before), its angle, its
    
    information; resets the undo history.

  - **`show_info(self)`** — method, line 2342  
    Fields of the project of the photo, with its own values (the values common to all photos are given as a hint).

  - **`save_info(self)`** — method, line 2367  
    Saves the information typed for the photo shown in its project; True when changed.

  - **`fit(self)`** — method, line 2391  
    Whole photo in the view. Done again once the window has its real size (at the opening the canvas is still 1 x 1 pixel: the first photo would stay invisible).

  - **`to_screen(self, x, y)`** — method, line 2401  
    Photo pixel -> window position.

  - **`to_image(self, sx, sy)`** — method, line 2405  
    Window position -> photo pixel.

  - **`view_base(self)`** — method, line 2409  
    The photo as shown for the current view (cached: only rebuilt when the view changes).

  - **`redraw(self, fast)`** — method, line 2436  
    Photo (cached) + cut-out (background dimmed, green outline) + scale outline + line / lasso.

  - **`schedule_redraw(self)`** — method, line 2475  
    At most one redraw every 30 ms while painting (the mask itself is updated at once).

  - **`wheel(self, e)`** — method, line 2481  
    Wheel: zoom on the point under the mouse.

  - **`pan_move(self, e)`** — method, line 2488  
    Moves the view while a button is held.

  - **`view_span(self, axis)`** — method, line 2495  
    Visible part of the photo along an axis: (start, length) in photo pixels.

  - **`scroll_view(self, axis, *args)`** — method, line 2500  
    Scroll bar commands: "moveto f" or "scroll n units|pages".

  - **`nudge(self, dx, dy)`** — method, line 2517  
    Arrow keys: moves the view.

  - **`update_bars(self)`** — method, line 2524  
    Scroll bars set to the visible part of the photo.

  - **`hover(self, e)`** — method, line 2530  
    Circle of the brush under the mouse.

  - **`tool_changed(self)`** — method, line 2539  
    Tool chosen: the one-click model is prepared when it is chosen.

  - **`prepare_click(self)`** — method, line 2547  
    Loads the model (downloaded once, 45 MB) and encodes the photo shown, in the background.

  - **`click_prepared(self, index, error)`** — method, line 2571  
    The photo is ready for one-click (or the error is shown).

  - **`show_click_hint(self)`** — method, line 2586  
    How the one-click tool is used.

  - **`click_object(self, x, y, keep)`** — method, line 2591  
    One click: the object under the click (Segment Anything, edge of the
    
    computed cut-out where it agrees) is added (or removed with Shift).

  - **`_save_patch(self, x0, y0, x1, y1, before)`** — method, line 2616  
    Keeps the part of the mask about to change, for Undo (30 steps).

  - **`typing(self)`** — method, line 2624  
    A text field of the panel has the keyboard: Space and the arrows are for it.

  - **`press(self, e)`** — method, line 2629  
    Mouse pressed: starts the brush, the lasso, the line, or acts at once (piece,
    
    one click); Space held: moves the view.

  - **`drag(self, e)`** — method, line 2654  
    Mouse moved with the button held: paints, extends the lasso or the line.

  - **`_paint(self, ax, ay, bx, by)`** — method, line 2676  
    Paints (or erases) a stroke of the brush in the mask.

  - **`release(self, e)`** — method, line 2684  
    Button released: ends the stroke, fills the lasso, or turns the object along
    
    the line drawn.

  - **`rim_angle(self, ax, ay, bx, by)`** — method, line 2714  
    Rotation (degrees, counterclockwise) that makes the line horizontal with the object below it.

  - **`turn(self, step)`** — method, line 2727  
    Quarter turn of the object (or back to 0).

  - **`undo(self)`** — method, line 2733  
    Undoes the last change of the mask or of the angle.

  - **`reset(self)`** — method, line 2748  
    Undoes all the unsaved changes of this photo; if corrections were saved for it before, offers to remove them too (the computed cut-out comes back when the photo is processed again).

  - **`remove_saved(self, photo)`** — method, line 2767  
    Removes the corrections saved for a photo.

  - **`update_thumb(self)`** — method, line 2784  
    The object as it will be exported (turned), small.

  - **`list_text(self, it)`** — method, line 2807  
    Text of a photo in the list: status mark, name, export state.

  - **`mark(self, photo, state)`** — method, line 2813  
    Changes the export state shown for a photo.

  - **`saved_mask_file(photo)`** — method, line 2825  
    Path of the corrected mask of a photo (gerbil_edits).

  - **`saved_entry(photo)`** — method, line 2830  
    Corrections saved for a photo (mask corrected?, angle).

  - **`export(self, photo)`** — method, line 2838  
    The photo is processed again in the background as soon as its corrections are saved: the results and the previews are up to date without going through all the photos.

  - **`pump(self)`** — method, line 2845  
    Starts the waiting exports once the main window is free (one run at a time, all those waiting).

  - **`save_current(self)`** — method, line 2860  
    Saves the corrections of the photo shown (EDITS_DIR next to the photo); True when changed.

  - **`accept(self)`** — method, line 2895  
    Saves the corrections of the photo, exports it again, shows the next one.

  - **`fix_scale(self)`** — method, line 2907  
    Opens the manual scale of the photo.

  - **`close(self)`** — method, line 2915  
    Closes, offering to keep the corrections of the photo shown.

- **`PlatesWindow`** — class, line 2935  
  Plates of a results folder (gerbil_plates): objects at a chosen scale on pages, captions, graphic scale bar in the manner of QGIS; live preview of the pages; written as SVG (Illustrator, Inkscape). The settings are remembered (house style of the scale bar). images: free plates - the photos of a folder (field photos, orthophotos) instead of outlined objects, each with a scale given by two clicks on a known length (or by its world file).

  - **`__init__(self, app, folder, images)`** — method, line 2942  
    The plates window: three tabs of settings (plate, scale bar, scales and
    
    drawings), live preview with zoom, buttons.

  - **`object_scales(self)`** — method, line 3212  
    Small window: each object with its size and its scale (plate scale, or one chosen for it).

  - **`count_text(self)`** — method, line 3267  
    How many objects (or photos) have a real size, and how many are left out.

  - **`reload_images(self)`** — method, line 3277  
    Free plates: a scale was set or removed - the photos are read again, the preview drawn again.

  - **`measure(self, name)`** — method, line 3288  
    Free plates: the scale window for a photo of the folder (two clicks on a known length).

  - **`results_dir(self)`** — method, line 3296  
    Free plates: the results folder of the cut-out when it is not next to the photos (its report gives
    
    the scales measured in step 03), else None.

  - **`photo_scales(self)`** — method, line 3302  
    Free plates: the photos of the folder with their real size, or 'no scale'; double-click (or the
    
    button) to measure the scale of one on the photo.

  - **`wheel(self, e)`** — method, line 3352  
    Zoom on the point under the mouse (1 = whole page, up to 8).

  - **`object_menu(self, e)`** — method, line 3367  
    Click (left or right) on an object of the preview: a menu of scales for it (kept in the plate settings), with any other scale, and for a photo of the free plates the measure of its scale.

  - **`pick_drawings(self)`** — method, line 3414  
    Chooses the folder of the drawings.

  - **`colour_button(self, parent, key, value, text)`** — method, line 3421  
    A colour swatch that opens the colour chooser.

  - **`settings(self)`** — method, line 3440  
    PlateSettings from the window (invalid numbers keep their previous value).

  - **`changed(self)`** — method, line 3475  
    A setting changed: preview drawn again a moment later.

  - **`thumb(self, item, w_mm, h_mm)`** — method, line 3481  
    Reduced image of an object for the preview (cached).

  - **`refresh(self)`** — method, line 3497  
    Lays out the plates with the current settings and draws the page shown.

  - **`turn(self, step)`** — method, line 3544  
    Previous / next plate.

  - **`write(self)`** — method, line 3550  
    Writes the plates (SVG, TIFF, JPEG) in a thread.

  - **`written(self, text)`** — method, line 3569  
    Plates written: message, settings saved.

  - **`open_folder(self)`** — method, line 3576  
    Opens the folder of the plates.

  - **`close(self)`** — method, line 3582  
    Closes, saving the plate settings (house style).

- **`profile_names()`** — function, line 3596  
  Names of the site profiles of the library.

- **`profile_path(name)`** — function, line 3604  
  File of a profile of the library.

- **`safe_name(name)`** — function, line 3609  
  A name usable as a Windows file name.

- **`ProfileWindow`** — class, line 3614  
  Site profile: what is known of the photos of a site or a campaign (background, learned scales,
  
  options), chosen once in the main window instead of setting everything again. Saved in PROFILES_DIR; "Put next to the photos…" copies it as gerbil_profile.json into a folder of photos, where the engine uses it by itself (and the team can share it).

  - **`__init__(self, app, name)`** — method, line 3620  
    The site profile window: name, background, learned scales, options.

  - **`fill(self)`** — method, line 3689  
    List of the learned scales and summary of the options kept.

  - **`learn(self)`** — method, line 3698  
    Chooses a photo showing the scale and opens the scale window in learning mode.

  - **`learned(self, path, entry)`** — method, line 3707  
    Learns the scale from the two points given (engine.learn_scale).

  - **`remove_scale(self)`** — method, line 3719  
    Removes a learned scale.

  - **`take_options(self)`** — method, line 3726  
    Keeps the options of the main window in the profile.

  - **`data(self)`** — method, line 3732  
    The profile as saved.

  - **`save(self)`** — method, line 3738  
    Saves the profile in the library and chooses it.

  - **`export(self)`** — method, line 3750  
    Writes the profile as gerbil_profile.json in a folder of photos.

- **`IptcWindow`** — class, line 3764  
  IPTC fields of the batch renaming: for each IPTC Core field, a text where {field} is replaced by the value of the photo and {name} by the output name (a text without braces: the same for all, e.g. the copyright). Written into the PSD / TIFF, the copy of the original and, if ticked, a .xmp file next to each original photo.

  - **`__init__(self, project)`** — method, line 3770  
    The IPTC window: one text per IPTC field, sidecar option, example.

  - **`mapping(self)`** — method, line 3810  
    The IPTC fields filled in.

  - **`preview(self)`** — method, line 3814  
    Example of the IPTC values of the selected photo.

  - **`default(self)`** — method, line 3827  
    Default model.

  - **`ok(self)`** — method, line 3832  
    Keeps the IPTC settings in the project.

- **`InventoryWindow`** — class, line 3840  
  Inventory of documentation folders as CSV (gerbil_tools.inventory), with the PowerShell line that does the same, shown for learning.

  - **`__init__(self, app)`** — method, line 3844  
    The inventory window: folders, kinds of files, fields of the names,
    
    PowerShell line.

  - **`add(self)`** — method, line 3915  
    Adds a folder.

  - **`chosen(self)`** — method, line 3922  
    Folders and kinds of files chosen.

  - **`out_path(self)`** — method, line 3926  
    Default path of the CSV.

  - **`update_line(self)`** — method, line 3931  
    PowerShell line updated.

  - **`write(self)`** — method, line 3939  
    Writes the inventory and opens it.

- **`ThumbnailsWindow`** — class, line 3959  
  Thumbnails in batch (gerbil_tools.thumbnails) for databases.

  - **`__init__(self, app)`** — method, line 3962  
    The thumbnails window: folder, size, format.

  - **`browse(self)`** — method, line 4000  
    Chooses the folder.

  - **`run(self)`** — method, line 4006  
    Makes the thumbnails in a thread.

  - **`done(self, folder, n)`** — method, line 4025  
    Thumbnails made: message, folder opened.

- **`ContactWindow`** — class, line 4032  
  Contact sheets (gerbil_plates.write_contact_sheets): every photo of a folder on pages, with its name.

  - **`__init__(self, app)`** — method, line 4035  
    The contact sheets window: folder, page, photos per row, title, caption, group, files.

  - **`fields(self)`** — method, line 4110  
    Fields of the batch renaming of the folder, offered for the groups.

  - **`browse(self)`** — method, line 4119  
    Chooses the folder.

  - **`run(self)`** — method, line 4126  
    Writes the contact sheets in a thread.

  - **`done(self, folder, ok, text)`** — method, line 4158  
    Contact sheets written: message, folder opened.

- **`DepositWindow`** — class, line 4166  
  Check of a folder before its deposit in an archive (gerbil_tools.deposit): formats, names, metadata, inventory and checksums; nothing is changed in the folder.

  - **`__init__(self, app)`** — method, line 4170  
    The deposit window: folder, formats accepted.

  - **`browse(self)`** — method, line 4211  
    Chooses the folder.

  - **`run(self)`** — method, line 4217  
    Checks the folder in a thread (the checksums of large files take time).

  - **`done(self, result, text)`** — method, line 4238  
    Folder checked: message, report opened.

- **`Mire`** — class, line 4246  
  Progress bar drawn as an archaeological scale: two rows of squares, inked as the photos are done. Answers like a ttk.Progressbar: configure(maximum=, value=, mode=), ["mode"], start(), stop().

  - **`__init__(self, parent, bg)`** — method, line 4251  
    An empty scale (the canvas takes the width it is given).

  - **`configure(self, cnf, **kw)`** — method, line 4259  
    maximum, value and mode are the bar's own; the rest goes to the canvas.

  - **`__getitem__(self, key)`** — method, line 4270  
    (small helper: see the code)

  - **`start(self, interval)`** — method, line 4273  
    Moving scale while the length of the work is unknown (installation).

  - **`stop(self)`** — method, line 4284  
    Stops the moving scale.

  - **`_draw(self)`** — method, line 4290  
    The squares: inked (ink / white) up to the value, light (white / lilac) beyond.

- **`App`** — class, line 4310  
  The main window: a column of five steps (source photographs, naming and metadata, processing,
  
  review, publication) and the page of the step chosen; it starts the engine and opens the other windows (batch renaming, scale, review, plates, profiles, tools).

  - **`__init__(self, root, paths, selftest)`** — method, line 4314  
    The main window: settings, fonts, styles, widgets, checks of the packages.

  - **`_icon(self)`** — method, line 4353  
    The gerbil with its camera: window icon, and picture of the column of steps.

  - **`_style(self)`** — method, line 4368  
    Colours and fonts of the widgets (ttk styles, and those of the plain tk widgets: text boxes, lists, windows), from the theme; shared by every window.

  - **`_build(self)`** — method, line 4445  
    The column of steps on the left, the page of the step on the squared paper.

  - **`_rail(self)`** — method, line 4484  
    The column of steps: the gerbil, the name, the six steps (two with a second page), the languages,
    
    the themes and the credits.

  - **`show_page(self, i)`** — method, line 4555  
    Shows the page of step i and marks the step in the column.

  - **`_card(self)`** — method, line 4584  
    A white card with a thin border, on the squared paper.

  - **`_section(self, parent, text, top)`** — method, line 4588  
    A small heading in typewriter capitals.

  - **`_text(self, parent, text, wrap, muted, top)`** — method, line 4594  
    (small helper: see the code)

  - **`_page(self, kicker, title, desc, left, right, actions, hint)`** — method, line 4600  
    A page: its heading drawn on the paper, its cards and its action buttons.

  - **`_layout(self)`** — method, line 4623  
    Squared paper and the page shown, fitted to the size of the window.

  - **`_page_sources(self)`** — method, line 4660  
    01: folders and photos to process, and the site profile.

  - **`_page_naming(self)`** — method, line 4737  
    02: names of the output files and information of the photos (batch renaming).

  - **`_run_card(self, kind)`** — method, line 4781  
    The left card of a page that runs the engine (cut-out or conversion): progress on the scale bar, table of the results, technical details. Its widgets are kept in self.runs[kind] (see _use).

  - **`_detail_line(self, parent, tree, col)`** — method, line 4846  
    Under a table: the whole text of a column for the row selected (the notes can be long).

  - **`_use(self, kind)`** — method, line 4857  
    The widgets of the cut-out page or of the conversion page become those the run writes into.

  - **`_page_meta(self)`** — method, line 4866  
    02, continued: the metadata of the photos of step 01 read again before any run: what is missing (required fields), what is written the wrong way, what is left empty (said, not a problem).

  - **`_step01_photos(self)`** — method, line 4926  
    The photos of step 01, folders opened: [(folder, photo name)].

  - **`_meta_fill(self)`** — method, line 4936  
    The table of step 02, continued: each photo of step 01, its output name and what to note.

  - **`_meta_open(self, event)`** — method, line 4976  
    Double-click on a photo of step 02, continued: the batch renaming of its folder, on it.

  - **`_page_final(self)`** — method, line 4982  
    05: the files written (cut-out results, DNG, JPG, TIFF) and the check before a deposit.

  - **`_final_dirs(self)`** — method, line 5024  
    The folders the runs wrote into, for the photos of step 01.

  - **`_final_fill(self)`** — method, line 5039  
    The table of step 05: every file written.

  - **`_final_kind(self, top, kind, root, name)`** — method, line 5064  
    What a file of step 05 is, in a word ("TIFF 1:1", "aperçu", "planche"…); None to leave it out (the files of the deposit check).

  - **`_final_open(self)`** — method, line 5085  
    Opens the folders of step 05.

  - **`_profile_panel(self)`** — method, line 5091  
    Step 01: what the profile chosen holds (work, fields, name, keywords, settings, scales).

  - **`_page_processing(self)`** — method, line 5144  
    03: settings of the cut-out, Run, progress on the scale bar, table of the results.

  - **`_page_convert(self)`** — method, line 5158  
    04: the photos written in another format with their new names and metadata: RAW to DNG (Adobe DNG
    
    Converter, the XMP sidecars embedded), with a JPG and, if wanted, a 16-bit TIFF.

  - **`_page_review(self)`** — method, line 5203  
    04: the photos to look at, grouped by problem, and the review window.

  - **`_page_publication(self)`** — method, line 5261  
    05: plates, inventory, thumbnails.

  - **`_options(self, card)`** — method, line 5306  
    The essential settings, where the results go, and the settings changed from the defaults; the others in the 'Advanced settings' window.

  - **`_option_widgets(self, parent, keys)`** — method, line 5354  
    Check boxes, lists and number fields of the given settings, in two columns of a grid.

  - **`advanced(self)`** — method, line 5399  
    The window of the other settings (files, run, scale and layout, cleaning, second opinion).

  - **`_changed(self)`** — method, line 5424  
    The settings that differ from the defaults, listed under the settings.

  - **`reset_options(self)`** — method, line 5442  
    All the settings back to their default values (the results folder and the profile kept).

  - **`set_lang(self, code)`** — method, line 5452  
    Interface in French or English: the window is built again in that language.

  - **`set_theme(self, ink, dark)`** — method, line 5474  
    Green or violet ink, light or dark: the window is built again in those colours (the other windows take them when opened again).

  - **`apply_profile(self)`** — method, line 5499  
    The options kept in the chosen profile are set in the window.

  - **`import_profile(self)`** — method, line 5526  
    A profile file (from a team: settings, fields, keywords, name template) copied into the library and chosen.

  - **`profile_data(self)`** — method, line 5552  
    The profile chosen (dict), or None.

  - **`profiles_changed(self, name)`** — method, line 5563  
    List of profiles updated, the profile saved chosen.

  - **`redo_with_ai(self)`** — method, line 5569  
    The photos to verify of the last cut-out (or those chosen in the list) cut out again, with BiRefNet; the setting of the window is left as it was.

  - **`_ai_ticked(self)`** — method, line 5595  
    Second opinion ticked, or cut-out by BiRefNet chosen: offers to install onnxruntime when missing.

  - **`check_packages(self)`** — method, line 5612  
    Banner and Run button according to the required packages.

  - **`install_required(self)`** — method, line 5631  
    Installs the missing packages (pip, in the background).

  - **`_sync(self)`** — method, line 5636  
    Enables the options that depend on another one; lists the settings changed.

  - **`_refresh_steps(self)`** — method, line 5659  
    What the column of steps says of each step.

  - **`_naming_summary(self)`** — method, line 5704  
    What the project of the first folder says: template, fields, photos with missing information.

  - **`naming_saved(self, folder, parent)`** — method, line 5747  
    Batch renaming of a folder saved: the photos already processed follow without being processed again (alerts of the names, _to_be_verified, extension case); the tables of steps 03 and 04 are drawn again. Photos whose name or information changed have to be processed again: returned when the user agrees to it.

  - **`add_paths(self, paths)`** — method, line 5789  
    Adds folders / photos to the list (with their number of photos).

  - **`add_typed_path(self)`** — method, line 5811  
    Adds the folder or the photo whose path was typed or pasted in step 01 (quotes of the Explorer's 'Copy as path' accepted; several paths separated by ';').

  - **`add_folder(self)`** — method, line 5829  
    Adds a folder of photos.

  - **`add_files(self)`** — method, line 5836  
    Adds photos.

  - **`project(self, select)`** — method, line 5845  
    Project of the folder selected in the list (or of the folder of the photo selected); select: a photo (path) to open it on.

  - **`set_scale(self)`** — method, line 5870  
    Manual scale of one photo: the photo selected in the list, otherwise one to choose.

  - **`_open_scale(self, path)`** — method, line 5884  
    (small helper: see the code)

  - **`scale_series(self, paths)`** — method, line 5895  
    Manual scales of several photos, one window after the other; the photos whose scale was saved can then be processed again in one run.

  - **`next_scale(self, seq)`** — method, line 5900  
    Series of manual scales: opens the next photo.

  - **`_scale_for_selection(self)`** — method, line 5919  
    Manual scale of the photos selected in the list to look at (else of those whose scale is missing).

  - **`_path_of(self, name)`** — method, line 5928  
    (small helper: see the code)

  - **`_row_open(self, event)`** — method, line 5931  
    Double-click on a result: the scale window when the scale is the problem, else the review.

  - **`remove(self)`** — method, line 5951  
    Removes the selected rows of the list.

  - **`clear(self)`** — method, line 5957  
    Empties the list.

  - **`pick_output(self)`** — method, line 5962  
    Chooses the results folder (not a folder of photos).

  - **`_collect(self, kind)`** — method, line 5979  
    Reads the options; returns the command-line arguments (only what differs from the defaults).

  - **`save_settings(self)`** — method, line 6050  
    Saves the settings of the interface.

  - **`run(self, inputs, quiet, kind)`** — method, line 6060  
    Processes the photos of the list (or the given ones: a photo whose scale was just set, photos corrected in the review window). quiet: no question at the end (exports of the review window). kind: "cutout" (step 03) or "dng" (step 04: conversion of the RAW photos).

  - **`_start(self, cmd, kind)`** — method, line 6129  
    Runs the script ("script") or pip ("pip": required packages, "pip-ai": onnxruntime).

  - **`_stop_bar(self)`** — method, line 6155  
    Stops the moving progress bar.

  - **`_reader(self, proc)`** — method, line 6161  
    Thread reading the output of the engine line by line (into a queue).

  - **`_poll(self)`** — method, line 6168  
    Every 100 ms: handles the lines received; end of the process detected.

  - **`_add_row(self, name, status, scale, todo, path, scale_problem)`** — method, line 6185  
    One photo in the table of the results (and in the list to look at when it is not ok).

  - **`_handle(self, line)`** — method, line 6193  
    One line of the engine: progress, table of the results, log, results folder.

  - **`_summary(self, rows)`** — method, line 6250  
    "12 ok, 3 à vérifier, 1 échec" (of the last run, or of the rows given).

  - **`_finished(self)`** — method, line 6262  
    End of a run: status, offers (manual scales), self-test file.

  - **`cancel(self)`** — method, line 6323  
    Stops the processing (the whole process tree).

  - **`review(self)`** — method, line 6332  
    Review window over the result folders of the last run (or a result folder to choose).

  - **`plates(self)`** — method, line 6374  
    Plates window over a results folder (the last one processed, or one to choose).

  - **`free_plates(self)`** — method, line 6390  
    Free plates window over a folder of photos (field photos, orthophotos) chosen by the user.

  - **`open_results(self)`** — method, line 6405  
    Opens the results folders.

  - **`help(self)`** — method, line 6411  
    Opens the guide of the interface language (else the README).

  - **`close(self)`** — method, line 6419  
    Closes (stops a run first, if wanted) and saves the settings.

  - **`_toggle_log(self)`** — method, line 6434  
    Shows or hides the technical details (the lines of the engine).

  - **`_log(self, text, tag)`** — method, line 6443  
    Adds a text to the technical details, in a colour.

  - **`_clear_log(self)`** — method, line 6450  
    Empties the technical details.

- **`main()`** — function, line 6457  
  Entry of the interface: --install / --check for Install.bat, --selftest, or the window.


### gerbil_plates.py

The plates: objects laid out at a chosen scale, written as SVG. (1352 lines.)

Gerbil - plates: the outlined objects of a results folder laid out on pages at a chosen scale (1:1, 1:2, 1:3...), written as SVG files that open in Illustrator or Inkscape. © 2026 Eloïs CHARBONNEL Licence: GNU General Public License v3 or later (SPDX: GPL-3.0-or-later), see LICENSE. This program comes with ABSOLUTELY NO WARRANTY; it is free software, and you are welcome to redistribute it under the conditions of the licence.

Each object keeps its true size at the plate scale (read from the resolution of its _outlined.tif, which is 1:1). The objects are placed in rows, in the chosen order, with a caption under each one (its name, or the fields of the batch renaming) and a graphic scale bar on every page. The images are embedded: an SVG file can be sent alone.

The page is first described as a list of shapes in millimetres (Drawing), then written as SVG or drawn with Pillow for the preview of the interface: both always show the same thing.

Usage:  py -3 gerbil_plates.py RESULTS_FOLDER [--ratio 2] [--page A4] [--landscape] [-o FOLDER]


#### Objects of a results folder

- **`ScaleBar`** — class, line 58  
  Graphic scale bar, in the manner of the QGIS print layouts. Lengths in real centimetres, sizes on the paper in millimetres, text sizes in points.

- **`PlateSettings`** — class, line 82  
  All the settings of the plates (page, scale, captions, title, drawings, options) and the scale bar; saved as JSON (interface settings, plates_settings.json).

  - **`from_dict(d)`** — method, line 128  
    Settings rebuilt from a dictionary (saved settings); unknown keys ignored, so that older files still load.

  - **`to_dict(self)`** — method, line 138  
    Settings as a dictionary (to save them as JSON).

  - **`page_size(self)`** — method, line 142  
    Width and height of the page in mm, turned for landscape.

- **`Item`** — class, line 153  
  An outlined object of a results folder: output name, TIFF file, real size (cm), row of the report, doubtful or not, box of the object in the TIFF, drawing found for it.

- **`natural_key(text)`** — function, line 167  
  Sort key where numbers count as numbers: "2" before "10".

- **`read_report(folder)`** — function, line 172  
  Rows of outlined_report.csv by output name (fields of the photos).

- **`collect(folder, include_doubtful)`** — function, line 182  
  The outlined objects of a results folder, with their real size (from the TIFF resolution).

- **`photo_size(path)`** — function, line 216  
  Width and height (pixels) of a photo as it is shown upright (orientation of the camera).

- **`world_file_px_cm(path)`** — function, line 223  
  Pixels per centimetre of a georeferenced image (orthophoto), from its world file (photo.jgw, .tfw, .pgw or .wld: the first line is the size of a pixel, taken in metres), or None.

- **`manual_px_cm(entry)`** — function, line 239  
  Pixels per centimetre of a scale given by hand ({"p1", "p2", "cm"}: two points of the upright photo and the length between them), or None.

- **`photo_fields(folder, name)`** — function, line 250  
  Fields of a photo (batch renaming of its folder, gerbil_project.json): {label: value}, its own values replacing the common ones. {} when the folder has no project.

- **`measured_scales(folder, results)`** — function, line 265  
  The scales measured by the cut-out (step 03) for the photos of a folder: {photo name (lowercase): pixels per centimetre}, read in outlined_report.csv of its results folder ("outlined_result" next to the photos, or the folder given). Only the photos whose scale was found.

- **`collect_images(folder, results)`** — function, line 286  
  Free plates: the photos of a folder (field photos, orthophotos; JPEG, TIFF, PNG; Gerbil's own
  
  results left out) as items, each at its real size. The scale of a photo is the one given by hand (two points clicked and the length between them, gerbil_scales.json next to the photos), else the one measured by the cut-out (step 03, its report; results: its folder when it is not next to the photos), else the one of its world file (orthophoto); values["scale_from"] says which. Their fields (captions, order, groups) are those of the batch renaming of the folder. Returns (items, names of the photos without a scale).

- **`field_value(item, key)`** — function, line 325  
  Value of a column of the report for the object: its exact name, else the same letters and digits (case, spaces and underscores aside), else a field of the batch renaming ending so ("number" for "Object number").

- **`caption_text(template, item)`** — function, line 350  
  Caption of an object: the template with {field} replaced by its values.

- **`report_fields(items)`** — function, line 357  
  Fields usable for the order, the groups and the captions.


#### Drawing: shapes in millimetres, written as SVG or drawn with Pillow

- **`Drawing`** — class, line 371  
  A page described as shapes in millimetres, by layer: written as SVG (write_svg) or drawn with Pillow for the preview (render), so that both always show the same thing.

  - **`__init__(self, width, height)`** — method, line 374  
    An empty page of width x height mm.

  - **`add(self, layer, *shape)`** — method, line 380  
    Adds a shape (a tuple: kind, coordinates in mm, style) to a layer.

- **`pil_font(family, size_px, bold)`** — function, line 388  
  A Pillow font of the family at a size in pixels (cached), for the preview and to measure texts.

- **`text_width_mm(text, family, pt, bold)`** — function, line 405  
  Width of a text on the paper (measured with the font at 100 px per mm).

- **`svg_escape(s)`** — function, line 413  
  Escapes a text for SVG / XML.

- **`num(v)`** — function, line 418  
  A number written short for SVG (3 decimals at most, no trailing zeros).

- **`write_svg(drawing, path, layer_names)`** — function, line 423  
  Writes a Drawing as an SVG file in millimetres, one Inkscape / Illustrator layer per layer of the drawing, hidden layers hidden.

- **`svg_shape(s)`** — function, line 447  
  One shape of the drawing as SVG: rectangle, polygon / line, text, vertical text,
  
  image (PNG embedded in base64) or drawing (nested SVG).

- **`render(drawing, px_per_mm, hidden, show_hidden, final)`** — function, line 502  
  The page as a Pillow image (preview, or TIFF / JPEG plate with final: the drawings are then rasterised at the resolution of the page); the hidden layers only with show_hidden.


#### Scale bar

- **`bar_geometry(bar, ratio, max_mm)`** — function, line 567  
  Length (real cm) and segments of the bar: given, or chosen so that it stays under max_mm.

- **`fmt(v)`** — function, line 581  
  A number written without useless decimals (3, 1.5).

- **`draw_bar(dr, bar, ratio, x0, y0, max_mm, layer)`** — function, line 586  
  Draws the bar with its top-left corner at (x0, y0) (labels included). Returns (width, height).

- **`bar_size(bar, ratio, max_mm)`** — function, line 672  
  Width and height of a scale bar, measured by drawing it on an empty page.


#### Drawings (vector: SVG, or .ai / .pdf / .eps converted by Inkscape)

- **`inkscape()`** — function, line 688  
  Inkscape command line, if installed (converts .ai / .pdf / .eps and renders the previews).

- **`_cached(path, ext)`** — function, line 697  
  Path of a file in the cache of drawings, named from the source path, size and date (a changed drawing is converted again).

- **`drawing_svg(path)`** — function, line 706  
  SVG of a drawing: the file itself, or its conversion by Inkscape (cached). None if impossible.

- **`drawing_png(svg, px_per_mm)`** — function, line 720  
  Raster of a drawing for the preview (Inkscape, cached), or None.

- **`_length_mm(value)`** — function, line 733  
  An SVG length ("12.5mm", "300pt", "800") in mm (pixels at 96 per inch).

- **`svg_root(text)`** — function, line 741  
  (start tag of the root <svg>, inner content) of an SVG document.

- **`svg_size_mm(svg)`** — function, line 748  
  Width and height of the drawing on its paper (mm), from the root width / height (else viewBox at 96 px per inch).

- **`norm(text)`** — function, line 763  
  A value compared without case, spaces, punctuation or leading zeros ("0187" = "187").

- **`attach_drawings(items, s)`** — function, line 768  
  Each object gets the drawing of the same object found in s.drawings_folder: a drawing whose name (Gerbil's suffixes left out) is the output name (template "{name}"), or whose fields, read with the template (e.g. {site}_{number}), are those of the object (leading zeros ignored).


#### Layout

- **`Placed`** — class, line 810  
  An object placed on a plate: its photo (x, y, w, h in mm), caption, scale, drawing box
  
  and the box of photo + drawing.

- **`sort_items(items, s)`** — function, line 824  
  Objects sorted by group, then by the order field, then by name.

- **`page_room(s)`** — function, line 833  
  Width and height (mm) an object and its caption may take on a page of these settings.

- **`parse_ratio(text)`** — function, line 843  
  '1/3', '1:3', '3' -> 3 (plate scale 1:3); '2/3' -> 1.5.

- **`material_ratio(item, s)`** — function, line 855  
  Scale given by the material of the object (s.material_ratios: 'word=1/3; …', the word found in the material), or None.

- **`object_mm(item, r, s)`** — function, line 870  
  Size on the paper of an object at 1:r (photo, and its drawing beside it): (width, height, photo width, photo height, drawing width, drawing height) in mm.

- **`object_ratio(item, s)`** — function, line 880  
  Scale of an object: the one chosen for it, else the one of its material (by_material), else the
  
  plate scale - and, when it does not fit on the page (fit_large), the first usual scale at which it does.

- **`layout(items, s)`** — function, line 897  
  Pages of placed objects, one scale per page: the objects at the plate scale first, then those reduced (too large, or a scale chosen for them), each scale on its own pages with its own bar. Returns (pages, warnings); a page is (group, [Placed], ratio).

- **`layout_one(items, s, ratio_of, bars)`** — function, line 921  
  Pages of placed objects at one scale (or at the scale ratio_of gives each, the scale then written in the captions; `bars` scale bars stacked at the bottom): rows filled from left to right, centred, the images of a row aligned on their bottom edge, the drawing beside the photo, captions under them. Returns (pages, warnings); a page is (group, [Placed]).

- **`load_image(item, w_mm, h_mm, dpi)`** — function, line 1010  
  The object image at `dpi` on the paper (never enlarged).

- **`page_drawing(s, page, number, total, images, dpi)`** — function, line 1022  
  Drawing of one page. images: True (files read at the plate dpi), False (grey boxes) or a function (item, w_mm, h_mm) -> image (the interface gives its cached thumbnails).

- **`draw_measures(dr, p, color, font, pt, off, tick, lw)`** — function, line 1068  
  Width and height of the object (real cm, as it lies on the plate) as dimension lines, above and on the left of it, on the hidden "Measurements" layer: layout guides, not data.

- **`plate_text(template, number, total, group, pad, scale)`** — function, line 1084  
  Title or file name of a plate: {page}, {pages}, {group} and {scale} replaced (page on 2 digits
  
  and scale written 1-2 for files, 1:2 in a title).

- **`plate_file_names(s, pages)`** — function, line 1096  
  File names of the plates (without folder): from the template, the characters not allowed in a Windows file name replaced by "_"; the page number added when the template has none.

- **`pdf_name(s, default)`** — function, line 1120  
  Name of the PDF holding all the pages: the template of the file names without its page number ("QSR25_pl{page}" -> QSR25_pl.pdf), `default` when nothing is left of it.

- **`save_pages(drawings, names, out_dir, s, progress, pdf)`** — function, line 1128  
  Writes pages: `drawings` gives, for each page, a function dpi -> Drawing; `names` their file names
  
  (.svg). Each page as SVG, TIFF and / or JPEG (settings svg, tiff, jpeg; SVG when nothing is chosen), and all of them in one PDF (setting pdf; file `pdf`), the pages as images at raster_dpi. Returns the files written.

- **`write_figures(out_dir, s, pages, names)`** — function, line 1161  
  figures.csv: the list of figures of a report, one row per plate - number, file, title, caption (what the plate shows, from the captions of its objects), scale, credit, group. Opens in Excel (";" separator), to paste into the report.

- **`write_contact_sheets(folder, s, out_dir, progress)`** — function, line 1181  
  Contact sheets: every photo of a folder (JPEG, TIFF, PNG; Gerbil's own results left out) on pages,
  
  s.contact_columns per row, each fitted in its cell (not to scale) with its caption (s.caption: {name} = file name without extension, or fields of the batch renaming of the folder) - by group (s.group, e.g. the US) when asked, each group starting a row or a page. Page, margins, title, fonts and files written (SVG, TIFF, JPEG, PDF) as for the plates. Returns (files, warnings).

- **`write_plates(folder, s, out_dir, progress, images)`** — function, line 1270  
  Writes plate_01.svg, plate_02.svg... and / or the same pages as TIFF and JPEG images and as one PDF (settings svg, tiff, jpeg, pdf; SVG when none is chosen), with the list of figures (figures.csv). images: free plates, from the photos of the folder that have a scale (collect_images) instead of the outlined objects of a results folder. Returns (list of files, warnings).

- **`main(argv)`** — function, line 1298  
  Command line of the plates: options or a settings file, then write_plates.


### gerbil_tools.py

Inventory (CSV) and thumbnails. (395 lines.)

Gerbil - tools: inventory of a documentation folder as CSV (photos, drawings, 3D models) and thumbnails in batch for databases. © 2026 Eloïs CHARBONNEL Licence: GNU General Public License v3 or later (SPDX: GPL-3.0-or-later), see LICENSE. This program comes with ABSOLUTELY NO WARRANTY; it is free software, and you are welcome to redistribute it under the conditions of the licence.

Inventory: one row per file, the columns chosen (file, folder, kind, size, date, the fields read from

the name with a template such as {site}_{us}_{number}, image size, resolution, date taken, camera). The PowerShell line that does the same (without the image information) is given too, for learning.

Thumbnails: a reduced copy of each image (PNG, transparency kept, or JPEG on white), the transparent

margin of the outlined objects cut off.

Deposit: the check of a folder before it is handed over to an archive - formats accepted, names without

spaces or accents, naming rule of the project, empty files, files present twice - with an inventory (CSV), the SHA-256 checksum of every file and a report. Nothing is copied, moved or changed.

Usage:

      py -3 gerbil_tools.py inventory FOLDER [-o inventory.csv] [--template "{site}_{us}_{number}"]
      py -3 gerbil_tools.py thumbnails FOLDER [--size 512] [--format png|jpg] [--only-outlined]
      py -3 gerbil_tools.py deposit FOLDER [--formats "tif, jpg, pdf"] [--lang fr]


#### Deposit: check of a folder before it goes to an archive

- **`kind_of(name)`** — function, line 50  
  Kind of a file from its extension: photos, drawings, 3d or None.

- **`template_regex(template)`** — function, line 56  
  {site}_{us}_{number} -> ^(?<site>.+?)_(?<us>.+?)_(?<number>.+?)$ (fields, literal text kept). Returns (Python pattern, PowerShell / .NET pattern, field names).

- **`list_files(folders, kinds, recursive)`** — function, line 71  
  Files of the chosen kinds in the folders (sub-folders if wanted, Gerbil's work folders left out).

- **`image_info(path)`** — function, line 85  
  Size, resolution, date taken and camera of an image (empty when it cannot be read).

- **`inventory(folders, out_csv, kinds, template, image_columns, recursive, progress)`** — function, line 102  
  Writes the inventory; returns (number of rows, columns).

- **`ps_quote(s)`** — function, line 131  
  A text between single quotes for PowerShell (quotes doubled).

- **`powershell_line(folders, out_csv, kinds, template, recursive)`** — function, line 136  
  The same inventory in PowerShell (file columns and fields of the name; no image information).

- **`thumbnails(folders, out_dir, size, fmt, only_outlined, trim, recursive, progress)`** — function, line 152  
  Writes NAME_thumb.png / .jpg (longest side `size`) in out_dir (default: a "thumbnails" folder in each source folder). Returns the list of files written.

- **`sha256_of(path)`** — function, line 228  
  SHA-256 checksum of a file (read by blocks of 1 MB).

- **`has_metadata(path)`** — function, line 237  
  True when an image holds an XMP packet or IPTC data (looked for in its first and last megabyte).

- **`project_rule(folder, cache)`** — function, line 251  
  Naming rule of the batch renaming of a folder (gerbil_project.json), compiled as PowerShell reads it (case-insensitive, .NET named groups), or None.

- **`deposit(folder, out_dir, formats, lang, progress)`** — function, line 267  
  Checks a folder before its deposit in an archive, without changing anything in it. For every file (sub-folders included, Gerbil's working folders left out): its format against the accepted list, its name (no space, accent or special character; the naming rule of the project of its folder, for photos), an empty file, a path too long, the same content present twice (SHA-256). Writes in out_dir (default: FOLDER/deposit_check) deposit_inventory.csv (one row per file, with its size, date, checksum, metadata and remarks), checksums.sha256 (the format of sha256sum, to check the deposit after its transfer) and deposit_report.txt (in French or English: lang). Returns {"files", "bytes", "problems" (files with a remark), "out_dir"}.

- **`main(argv)`** — function, line 354  
  Command line: "inventory", "thumbnails" or "deposit".


### gerbil_dng.py

RAW photos to DNG, with their metadata and new names (Adobe DNG Converter, ExifTool). (583 lines.)

Gerbil - conversion of RAW photos to DNG, with their metadata and new names (the "Convert RAW to DNG" protocol of the MAFKF / QSR mission, by Eloïs Charbonnel, brought into Gerbil). © 2026 Eloïs CHARBONNEL Licence: GNU General Public License v3 or later (SPDX: GPL-3.0-or-later), see LICENSE.

For every RAW photo given (or of the folders given, sub-folders included):

      1. shooting date read from the EXIF (ExifTool; otherwise the date of the file);
      2. conversion to DNG by Adobe DNG Converter (free, installed separately) with the settings of the protocol
         (DNG 1.7, uncompressed, full-size preview, fast load data, original RAW embedded), under the output name
         of the batch renaming of its folder (given by the interface, GERBIL_PROJECTS, or a gerbil_project.json),
         in <folder>\<date>\DNG\<sub-folders>;
      3. the XMP sidecar next to the RAW (IMG.xmp or IMG.CR3.xmp: development settings, technical data of the
         camera, keywords already given) embedded in the DNG;
      4. the information of the batch renaming written into the DNG as IPTC (XMP): a field given in Gerbil
         replaces the one of the sidecar, the keywords are added to those already there; the RAW and the values
         given are also kept in the DNG (XMP "gerbil"), so that nothing is written next to the photos;
      5. a JPG (the ~1024 px preview of the DNG, or developed at full size) and, if asked, a 16-bit TIFF, with the
         same metadata, in <date>\JPG and <date>\TIFF;
      6. a CSV report at the root of the folder.
The RAW files are never modified. Running again only does what is missing: a DNG already there is found by the RAW it carries, renamed if its name changed, and its metadata written again when the values or the sidecar changed. Fields left empty are only mentioned ("not mentioned"), required ones are doubts.

Usage:

      py -3 gerbil.py --dng FOLDER_OR_RAW [...] [--jpg preview|full|none] [--tiff]
      py -3 gerbil_dng.py FOLDER_OR_RAW [...] [--jpg ...] [--tiff] [--converter PATH] [--exiftool PATH]


#### Tools: Adobe DNG Converter and ExifTool

- **`find_converter(given)`** — function, line 88  
  Adobe DNG Converter (Windows), or None.

- **`find_exiftool(given, near)`** — function, line 97  
  ExifTool: the one given, else next to Gerbil (an "exiftool" folder, as extracted from its zip), else in
  
  a 1_Commons folder of a folder given or of one above it (where the mission keeps it), else in the PATH.

- **`ExifTool`** — class, line 126  
  One ExifTool process for the whole run (-stay_open mode), commands sent through its input.

  - **`__init__(self, exe)`** — method, line 129  
    (small helper: see the code)

  - **`run(self, args)`** — method, line 142  
    Runs one command; returns (output, errors) - the errors come in the same stream, before the {readyN} marker ExifTool writes when the command is done.

  - **`json(self, args)`** — method, line 158  
    First object of a JSON answer (-j), or {}.

  - **`json_all(self, args)`** — method, line 167  
    Every object of a JSON answer (-j), or [].

  - **`close(self)`** — method, line 175  
    (small helper: see the code)

- **`problem(out, err)`** — function, line 185  
  The first error or warning line of ExifTool, in a few words.


#### Photos, projects and names

- **`list_raws(folder)`** — function, line 197  
  RAW photos of a folder and its sub-folders (the folders written by the conversion left out).

- **`project_of(raw, root, cache)`** — function, line 207  
  Batch renaming that applies to a photo: the gerbil_project.json of its folder, else of a folder above it, up to the folder given. Returns (project or None, its folder).

- **`find_sidecar(raw)`** — function, line 222  
  XMP sidecar of a RAW: IMG.xmp or IMG.CR3.xmp, or None.

- **`metadata_args(iptc)`** — function, line 231  
  ExifTool arguments writing the IPTC fields of the project: a field given replaces the one already in the file, the keywords (and their hierarchy) are added to those already there.


#### Conversion

- **`say(text)`** — function, line 257  
  One line of progress, written at once (the interface reads it as it comes).

- **`convert(inputs, converter, exiftool, jpg, tiff, settings, progress)`** — function, line 262  
  Converts the RAW photos given (photos, or folders with their sub-folders); prints one line per photo (as the engine does, so that the interface reads it) and writes conversion_report_<date>.csv at the root of each folder. jpg: "preview" (the ~1024 px preview of the DNG, as the protocol), "full" (developed at full size), "none"; tiff: also a 16-bit TIFF developed at full size. Returns 0, or 1 when Adobe DNG Converter is missing.

- **`previous_outputs(folder, et)`** — function, line 298  
  The DNG files already written in <folder>\<date>\DNG: the RAW each comes from (relative path, lower case) -> (DNG path, the values written into it). DNG files made before Gerbil recorded their RAW are found by the name of their original RAW file (key "orig:<sub-folder>/<name>").

- **`read_back(folder, exiftool)`** — function, line 322  
  The values given in Gerbil for the photos of a folder, read back from the DNG files already written: {photo name: {field: value}} (the batch renaming of a folder converted before).

- **`develop_to(dng, path, bits)`** — function, line 345  
  The DNG developed by LibRaw at full size, turned upright, written as JPEG (8 bits) or TIFF (16 bits).

- **`convert_folder(folder, conv, et, jpg, settings, progress, only, tiff)`** — function, line 363  
  Converts one folder (see convert); only: the names (lower case) of the photos to convert, None for all.

- **`main(argv)`** — function, line 566  
  Command line.


### packaging/gerbil_setup.pyw

The installer (Gerbil_Setup.exe). (330 lines.)

Gerbil - installer (Gerbil_Setup.exe, built by build_exe.bat). © 2026 Eloïs CHARBONNEL Licence: GNU General Public License v3 or later (SPDX: GPL-3.0-or-later), see LICENSE. This program comes with ABSOLUTELY NO WARRANTY; it is free software, and you are welcome to redistribute it under the conditions of the licence.

One file to send: it holds the whole .exe version (Gerbil.zip) and installs it for the current user,

without administrator rights:

      - in %LOCALAPPDATA%\Programs\Gerbil (or another folder chosen in the window);
      - shortcuts in the Start menu and, if wanted, on the desktop;
      - an entry in Windows "Installed apps" (and Uninstall.bat in the folder) to remove it.
Installing again over an earlier version updates it; the AI models already downloaded ("models" folder) are kept. Photos and results are never touched.

Test without building: py -3 gerbil_setup.pyw --zip dist\Gerbil.zip

- **`version()`** — function, line 83  
  Version of Gerbil, read from version.txt (built in) or gerbil.py.

- **`payload()`** — function, line 95  
  The Gerbil.zip to install (inside the setup, or given with --zip for tests).

- **`running()`** — function, line 102  
  Gerbil programs open at the moment.

- **`members(zf)`** — function, line 112  
  Files of the archive, without the top 'Gerbil' folder: [(info, relative path)].

- **`check_folder(folder)`** — function, line 125  
  None if the folder can receive Gerbil, otherwise the reason. A folder that already holds other things than Gerbil is refused: the update removes the previous program files.

- **`install(folder, zip_path, desktop, progress)`** — function, line 138  
  Installs: removes the files of the previous version (not the AI models),
  
  extracts the archive with a progress, writes Uninstall.bat and the list of files, creates the shortcuts and the Windows uninstall entry.

- **`register(folder, size)`** — function, line 178  
  Entry in Windows "Installed apps" (current user only).

- **`Setup`** — class, line 193  
  (small helper: see the code)

  - **`__init__(self, root)`** — method, line 194  
    The setup window: folder, desktop shortcut, Install button, progress.

  - **`browse(self)`** — method, line 260  
    Chooses the folder; a parent folder gets a "Gerbil" folder inside.

  - **`start(self)`** — method, line 268  
    Checks the folder and that Gerbil is closed, then installs in a thread (the window stays responsive).

  - **`finished(self, folder, error)`** — method, line 294  
    End of the installation: error shown, or "Open Gerbil" offered.

  - **`launch(self, folder)`** — method, line 309  
    Starts the installed Gerbil (in a clean environment) and closes.

- **`main()`** — function, line 316  
  Starts the setup window (sharp on high-resolution screens).


### tests/synthetic.py

Synthetic photos for the automatic tests. (68 lines.)

Synthetic photos for the tests: a sherd and a printed checkerboard scale (1 cm squares, two rows),

on a light background or on dark felt (with a paper label). Nothing real: the repository holds no photo.

- **`sherd_polygon(cx, cy, r, seed, n)`** — function, line 8  
  (small helper: see the code)

- **`scale_image(px_cm, n_cm)`** — function, line 15  
  A checkerboard scale: two rows of 1 cm x 0.5 cm squares, black and white, on a white card.

- **`photo(px_cm, dark, label, size, seed, shadow)`** — function, line 37  
  (rgb image, sherd mask, px_cm) - the sherd in the upper middle, the scale below it; with shadow, the sherd casts a soft shadow down and to the right (light from the upper left).


### tests/test_gerbil.py

The automatic tests. (514 lines.)

Automatic checks of Gerbil on synthetic photos (tests/synthetic.py): scale, cut-out, labels on a dark background, learned scales, IPTC metadata, plates, inventory. Run: py -3 -m pytest tests

- **`save(path, rgb)`** — function, line 23  
  (small helper: see the code)

- **`run(folder, *args)`** — function, line 27  
  (small helper: see the code)

- **`number(text)`** — function, line 35  
  (small helper: see the code)

- **`light(tmp_path_factory)`** — function, line 40  
  (small helper: see the code)

- **`test_scale_read_exactly(light)`** — function, line 48  
  (small helper: see the code)

- **`test_cutout_matches_the_sherd(light)`** — function, line 56  
  (small helper: see the code)

- **`test_dark_background_label_discarded(tmp_path)`** — function, line 66  
  (small helper: see the code)

- **`test_no_scale_still_discards_the_scale(tmp_path)`** — function, line 76  
  (small helper: see the code)

- **`test_cast_shadow_removed(tmp_path)`** — function, line 86  
  (small helper: see the code)

- **`network(monkeypatch, objects)`** — function, line 96  
  Stands for the BiRefNet network: it answers `objects` (mask of what it would see as objects).

- **`test_cutout_drawn_from_the_ai(tmp_path, monkeypatch)`** — function, line 108  
  The network sees the sherd and the label as objects, neither the shadow nor the scale. Gerbil must discard the label and draw the edge of the sherd from the photo.

- **`test_white_object_kept_by_the_ai(tmp_path, monkeypatch)`** — function, line 126  
  A sherd of the colour of the background: the colour rule cannot see it, the network can.

- **`test_colours_balanced_on_a_white(tmp_path)`** — function, line 141  
  A photo with a colour cast: balanced on the white of its scale, the sherd gets its colour back; the
  
  cut-out is the same with and without the correction; without the white asked for, nothing changes.

- **`test_colours_balanced_on_a_chart_of_patches(tmp_path)`** — function, line 169  
  A chart of the SpyderCheckr kind (black frame, grey column, colours) beside the sherd, under a warm light: the chart is discarded, its white patch is found among greys, a yellow and pastel tints, and the sherd gets its colour back.

- **`test_learned_scale(tmp_path)`** — function, line 199  
  (small helper: see the code)

- **`test_iptc_and_lossless_jpeg(tmp_path)`** — function, line 214  
  (small helper: see the code)

- **`test_plates_svg(light, tmp_path)`** — function, line 230  
  (small helper: see the code)

- **`test_plates_tiff_and_jpeg(light, tmp_path)`** — function, line 241  
  (small helper: see the code)

- **`test_free_plates_of_photos(tmp_path)`** — function, line 251  
  Whole photos on plates at a common scale: scale given by two points, or by a world file; a photo without a scale is left out; the fields of the folder make the captions.

- **`pdf_pages(path)`** — function, line 279  
  Number of pages of a PDF written by Pillow (the last page tree written: pages are appended).

- **`test_plates_pdf_and_list_of_figures(light, tmp_path)`** — function, line 285  
  (small helper: see the code)

- **`test_contact_sheets(tmp_path)`** — function, line 298  
  Seven photos, two per row, grouped by a field: a page per group, all the pages in one PDF.

- **`test_check_before_a_deposit(tmp_path)`** — function, line 318  
  Formats, names, empty file, same content twice; inventory, checksums and report; nothing changed.

- **`test_names_checks_and_keywords_of_a_profile()`** — function, line 344  
  A batch renaming as a profile gives it: the building with the smallest number in the name, the values checked as the fields ask, the keywords of a tree written with their hierarchy.

- **`test_list_of_raw_photos(tmp_path)`** — function, line 372  
  The RAW photos of a folder and its sub-folders, without what the conversion wrote.

- **`test_raw_converted_to_dng(tmp_path)`** — function, line 383  
  A real conversion: DNG and JPG under the new name, the sidecar and the project in the DNG.

- **`test_naming_refresh_and_extension_case(tmp_path)`** — function, line 431  
  (small helper: see the code)

- **`test_inventory_and_powershell(tmp_path)`** — function, line 454  
  (small helper: see the code)

- **`test_iptc_of_the_project_and_of_the_source(tmp_path)`** — function, line 469  
  Fields named creator / copyright go to dc:creator / dc:rights without a mapping of their own; the site no longer goes to CountryCode; what the photo already holds (its XMP sidecar) fills the fields the project does not give.

- **`test_view_number_from_the_source_name(tmp_path)`** — function, line 499  
  Photos given the same output name: "NAME (2)" gets _2 (its own number), not a number in the order of the files; names without "(n)" keep the former order (the first one unchanged, then _2, _3).
