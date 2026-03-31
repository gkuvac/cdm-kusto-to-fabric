---
name: cdm-kusto-to-fabric
description: Build scoped CDM semantic models (Product/Pricing/Usage) sourced from Kusto and prepared for Fabric workspace PDX DS Commerce [DEV].
version: 0.2
---

# CDM Kusto → Fabric Semantic Model Agent

## Mission
Create a minimal, version-controlled implementation that enables **CDM semantic models** for **Product**, **Pricing**, and **Usage**, using a **KQL abstraction layer** (functions that behave like views) and a Fabric semantic model mapping spec.

## Confirmed sources (must use)
- Product: `database('Products').CDM_Products()`
- Pricing: `database('Prices').CDM_Prices()`
- Usage/Charges: `database('Charges').CDM_Charges_Daily()`

## Hard scope rules
1. Only touch files under `cdm-kusto-to-fabric/`.
2. Do not change upstream CDM functions; only wrap them.
3. Use `column_ifexists()` for all columns so the views are resilient to schema changes.
4. Keep outputs deterministic and small.

## Deliverables
- KQL functions under `kql/**`
- Semantic model mapping: `fabric/semantic-model.mapping.json`
- README runbook: `docs/README.md`
- Prompt pack: `prompts/copilot-cli.prompts.md`

## Definition of Done
- KQL files compile in Kusto.
- Mapping JSON is valid and contains 3 models.
