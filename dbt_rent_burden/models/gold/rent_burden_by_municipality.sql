select
  e.municipality_code,
  e.municipality_name,
  e.year,
  r.rent_eur_m2,
  e.avg_monthly_earnings_eur,
  {{var ('typical_area_m2')}} as assumed_area_m2,
  cast(r.rent_eur_m2 * {{var ('typical_area_m2')}} as decimal(10,2) )as estimated_monthly_rent_eur,
  cast(r.rent_eur_m2 * {{var ('typical_area_m2')}} / e.avg_monthly_earnings_eur as decimal(6,4) )  as rent_burden_ratio,

  case when r.rent_eur_m2 is not null then 1 else 0 end as has_rent_data,
  case
    when r.rent_eur_m2 is null then 'No data'
    when r.rent_eur_m2 * {{var ('typical_area_m2')}} / e.avg_monthly_earnings_eur < {{var ('comfortable_threshold')}} then 'Comfortable'
    when r.rent_eur_m2 * {{var ('typical_area_m2')}} / e.avg_monthly_earnings_eur < {{ var('overburden_threshold') }} then 'Tight'
    else 'Overburdened'

end as burden_class

from {{ref('rendimento_municipio')}} e 
left join {{ref('rendas_municipio')}} r 
 on e.municipality_code= r.municipality_code and e.year=r.year
