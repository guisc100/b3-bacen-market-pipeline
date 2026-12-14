# Architecture

Diagram and layer description to be written in week 8.

Layers (planned):
- raw: files as downloaded (data/raw, not versioned)
- bronze: typed copies of the source, loaded idempotently
- silver: cleaned staging models in dbt
- gold: star schema for BI
