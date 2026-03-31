# CDM Kusto → Fabric Semantic Models (Starter Kit)

## Confirmed CDM sources
- Product: `database('Products').CDM_Products()`
- Pricing: `database('Prices').CDM_Prices()`
- Usage/Charges: `database('Charges').CDM_Charges_Daily()`

## Target Fabric workspace
- `PDX DS Commerce [DEV]`

## Deploy to Kusto (one-time)
1) Open Kusto Web UI for your cluster and select the target database (where you want to create functions).
2) Run each file under `kql/**`.

## Validate quickly
- `product_v_DimProduct() | take 10`
- `pricing_v_FactPricing() | take 10`
- `usage_v_FactUsage() | take 10`

## Fabric semantic models
Use `fabric/semantic-model.mapping.json` to create three semantic models:
- `CDM Product (DEV)`
- `CDM Pricing (DEV)`
- `CDM Usage (DEV)`

## Notes
- All columns are created using `column_ifexists()` so schema drift won’t hard-break compilation.
