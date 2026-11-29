# COVID-19 analysis in MySQL

The [original SQL](./covid19-data-analysis.sql) explores historical deaths and vaccination data. It joins records by location and date and demonstrates aggregations, a common table expression, window functions and a view. [Portfolio case study](https://eugenetur.tech/projects/covid-pipeline/) · [Related Tableau case study](https://eugenetur.tech/projects/pandemic-tableau/)

The rolling sum of `new_vaccinations` counts doses. The alias `RollingPeopleVaccinated` comes from the original SQL and does not measure unique people. The raw CSVs and a reproducible import package are absent. The script references `portfolioproject.covid19deaths` and `portfolioproject.covid22vac`.

[Lines 100–112](./covid19-data-analysis.sql#L100-L112) are the excerpt used by the portfolio.
