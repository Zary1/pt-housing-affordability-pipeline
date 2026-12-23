select
    municipality_code, year,rent_eur_m2,rent_burden_ratio
from {{ ref('rent_burden_by_municipality') }}
where rent_eur_m2 < = 0 or (rent_burden_ratio is not null) and (rent_burden_ratio < 0.05 or rent_burden_ratio >1)