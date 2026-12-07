# odfw-survey-maps

Map images for the ODFW map feedback survey in Qualtrics. GitHub Pages hosts the images, and the survey loads each one by URL:

```
https://angelazhu2.github.io/odfw-survey-maps/maps/<slug>/<file>.png
```

The Qualtrics Loop & Merge fields fill in the survey, with one loop per species: Field 1 = common name, Field 2 = scientific name, Field 3 = slug (the folder name under `maps/`). Each image points at `.../maps/${lm://Field/3}/<file>.png`.

- Every file is currently a gray placeholder. To replace one, save the real map under the same name. Renaming a file breaks its image in the survey.
- `c3_tbd.png` is a temporary name.

## Making a matching map

Use `scripts/basemap.py` it has the projection info. The Oregon outline it uses, `data/oregon.geojson`, is the same polygon as Oregon in `cb_2024_us_state_20m.shp` from Logan's original code.
