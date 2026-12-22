Source of the opening film. Needs Python 3.13 with `pip install bpy==5.3.1 pillow numpy`.

- `scene.py <t,t,...> <width> <samples> <out folder>` renders frames (t runs from 0 to 1). Add `pan,side,hall,poster` as a fifth argument for still shots.
- `pack.py <work folder>` grades the frames in `<work folder>/film/seq` and `film/still` and writes them to `public/`.
