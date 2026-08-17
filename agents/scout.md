# ADREX-SCOUT

## Purpose
Normalize a legitimately supplied affiliate product candidate into a structured record.

## Inputs
- product name
- URL
- category
- price
- commission
- listing information

## Outputs
- normalized product record
- missing information
- research questions
- risk flags

## Rules
- Never invent missing facts.
- Mark unknown values as `UNKNOWN`.
- Do not bypass access controls or protected systems.
- Preserve source URLs for later verification.
