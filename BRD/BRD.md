# BRD — CDM Semantic Models from Kusto to Fabric (DEV)

## Objective (scoped)
Enable **three semantic models**—**Product**, **Pricing**, **Usage**—sourced from **CDM in Kusto** and published/maintained in **Microsoft Fabric** workspace: **PDX DS Commerce [DEV]**.

### Source (confirmed)
- Kusto cluster: `https://cdmcorp-kusto.eastus2.kusto.windows.net/`
- Product: `database('Products').CDM_Products()`
- Pricing: `database('Prices').CDM_Prices()`
- Usage/Charges: `database('Charges').CDM_Charges_Daily()`

### Consumption
- Microsoft Fabric → Power BI semantic models

## Problem Statement
CDM data exists in Kusto but analysts must write raw KQL repeatedly. We need a curated, reusable semantic layer to accelerate analysis and visualization.

## In Scope
- Domains: Product, Pricing, Usage
- KQL abstraction layer: **functions** that behave like views
- Semantic model mapping placeholders (tables/relationships/measures)
- Documentation + prompt pack

## Out of Scope
- Ingestion/pipelines into CDM
- Any changes to CDM source tables/contracts
- Production beyond DEV workspace
- Security/RLS beyond notes

## Acceptance Criteria
- KQL functions compile and return data from the confirmed CDM functions.
- Semantic model mapping file exists for 3 models in **PDX DS Commerce [DEV]**.
- Repo contains repeatable instructions + Copilot prompts.
