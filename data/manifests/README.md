# Data Manifests

Only manifests and documentation are tracked in Git. Images remain in the
team's shared data location.

## `images.csv`

Required columns:

| Column | Meaning |
|---|---|
| `image_id` | Stable unique image identifier |
| `path` | Relative path to the image in the shared dataset root |
| `class_id` | Class identifier from `configs/classes.yaml` |
| `location` | Campus outlet or collection area |
| `capture_session` | Group identifier for the original tray or capture session |
| `collector` | Team member or anonymous collector code |
| `split` | `train`, `val`, or `test` |

## `nutrition.csv`

Required columns:

| Column | Meaning |
|---|---|
| `class_id` | Matching visual class identifier |
| `serving_name` | Standard or size-band name |
| `serving_g` | Serving mass in grams |
| `energy_kcal` | Energy per serving |
| `protein_g` | Protein per serving |
| `fat_g` | Fat per serving |
| `carbohydrate_g` | Carbohydrate per serving |
| `source` | Database or documented calculation source |
| `note` | Substitution or uncertainty note |
