# Campus Food Recognition and Nutrition Estimation

WQF7006 Computer Vision and Image Processing group project at Universiti Malaya.

The project will recognise a campus meal from a photograph and estimate its
nutritional composition using documented standard servings.

## Current Phase

The team is preparing the first data pilot and reproducible baseline. The first
technical milestone is a small end-to-end pipeline that runs from an image to a
top-three dish prediction and a nutrition lookup.

## Repository Layout

```text
app/                          User-facing prototype entry point
configs/                      Runtime, model, class, and split configuration
data/
  manifests/                  Tracked CSV manifests; not the images themselves
  raw/                        Original images (ignored by Git)
  interim/                    Temporary processed data (ignored by Git)
  processed/                  Model-ready data (ignored by Git)
docs/                         Proposal, report framework, and presentation files
experiments/                  Experiment records and evaluation summaries
notebooks/                    Exploratory notebooks and analysis
scripts/                      Team utility scripts and operational commands
src/campus_food_vision/
  contracts.py                Shared domain and interface data models
  config.py                   Configuration loading boundary
  pipeline.py                 End-to-end application orchestrator
  cli.py                      Command-line entry point
  data/                       Dataset manifests, validation, splitting, loading
  models/                     Model interfaces, registry, and architectures
  training/                   Training loop, metrics, and experiment logging
  inference/                  Image preprocessing and top-k prediction
  nutrition/                  Nutrition lookup and serving-size conversion
tests/                        Automated structure, contract, and unit tests
```

Core algorithm functions are intentionally left as documented stubs during
the first scaffold. Implement each module behind its existing public contract.

## Data Policy

Do not commit raw or processed food images, model weights, or private data to
Git. Store shared image data in the team's approved cloud drive and commit only
manifest files, configuration, and documentation.

The final image train/validation/test split must group photographs by original
tray or capture session to prevent leakage.

## Project Scope

- Campus: Universiti Malaya main campus
- First release: single dominant dish per image
- Candidate classes: 20, reduced to 15-20 after the data pilot
- Model baseline: ImageNet-pretrained MobileNetV3
- Nutrition sources: Malaysian Food Composition Database, with documented
  USDA FoodData Central fallbacks
- User output: top-three dish suggestions, confidence, serving choice, and
  approximate nutrition

## Team Workflow

1. Create a short-lived branch for each feature or experiment.
2. Keep changes focused and describe the purpose in each commit.
3. Never force-push `main`.
4. Open a pull request when another member should review the change.
5. Record model results under an experiment ID rather than overwriting prior
   results.

The main branch is protected by team convention. Do not commit secrets,
credentials, personal images, or large data files.
