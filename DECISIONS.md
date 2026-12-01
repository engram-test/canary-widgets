# Decisions

## 2026-03-02: pin pydantic to 2.x

The widget schema (widgets/__init__.py) validates prices with pydantic 2
field validators. pydantic 3 changes the shape of validation errors, and our
API returns those errors to clients verbatim, so upgrading would change the
API's error format. We stay on 2.x until the API maps errors itself.

## 2026-05-18: prices in integer cents

Floats rounded inconsistently across bulk discounts. All prices are integer
cents; config/pricing.toml stores cents.
