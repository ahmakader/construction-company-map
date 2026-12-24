# Your sheets | الشيتات

Dates: `2026-12-24` or `24/12/2026` (day first). Yes/no: `yes` `no` `نعم` `لا`. Working examples are in [`data/`](../data).

| File | Columns | بالعربي | Notes |
|---|---|---|---|
| `sites.csv` | site, lat, lon, stage, stages_total, stage_name | المواقع ومكانها ومرحلتها | lat/lon: two numbers from Google Maps (the data page and --add also take a full Maps link in lat) |
| `workers.csv` | worker, day_rate_egp | العمال ويومية كل واحد | |
| `attendance.csv` | date, worker, site, lat, lon, hours | الحضور ومكان التسجيل | names must match sites and workers |
| `trucks.csv` | truck, lights, tires, brakes, license_expiry | العربيات | `ok` / `سليم`, anything else is an alert |
| `fuel.csv` | truck, week, km, liters | البنزين | week: `prev` or `this` |
| `leads.csv` | name, message, budget_egp, area_m2, start_within_days, unit, replied, quote_sent, last_contact | العملاء الجداد | unit and last_contact can be empty |
| `progress.csv` | date, site, note, photos | يومية الموقع | |
| `boq.csv` | project, item, qty_boq, qty_used, qty_done_approved, unit, unit_price_egp | المقايسة | one project |
| `previous_payments.csv` | project, certificate_no, paid_egp, retention_pct | المستخلصات اللي فاتت | one row |
| `installments.csv` | client, unit, due_date, amount_egp, paid | اقساط العملاء | |
| `materials.csv` | material, on_hand, daily_use, lead_days, unit | المخزن | lead_days: days until an order arrives |

`company.json`: `name`, `currency`, `gps_radius_m` (allowed distance from the site in metres).
