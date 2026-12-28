# Data Engineering · FlyOnMap study plan

**28 Dec 2026 – 21 Apr 2027** · Monday–Saturday · දවසකට පැය 3 · Sunday විවේකය

**අවසාන ඉලක්කය** — Sample booking events වලින් දවසේ confirmations සහ cancellations ගණන් කරලා උදේ 8ට ලැබෙන report එකක් හදන්න. එකම file එක දෙපාරක් ආවත් ගණන් වෙනස් නොවිය යුතුයි. File එකක් අඩු නම් report එක incomplete කියලා පෙන්වන්න. වෙන කෙනෙකුට README එකෙන් project එක run කරන්න පුළුවන් වෙන්න ඕනේ.

[මුල් සටහන](01-fundamentals/01-data-engineering.md) · [Day 01 SQL](01-fundamentals/02-day-01.md) · [Darshil Parmarගේ වීඩියෝව](https://youtu.be/5ubG_ui8cfM)

## දැන් පටන් ගන්න තැන

අපි grain, duplicate records, GROUP BY, WHERE සහ HAVING ගැන කතා කළා. ඊළඟට ඒ දැනුම booking history එකකට යොදමු. SQL sessions වලදී නැවත තනියම ලියලා බලමු. ACID වල Consistency සහ Isolation සතිය 3ට තියාගමු.

### Week 01 · එක booking එකක් report එකට යන හැටි

| දවස | එක ඉලක්කයක් | ඉවරයි කියලා පෙන්වන වැඩේ |
|---|---|---|
| Mon 28 Dec | Current state සහ event history වෙන් කරන්න | පහළ උදාහරණයට booking rows සහ event rows අඳින්න. |
| Tue 29 Dec | Generation, storage, ingestion, transformation, serving හඳුනාගන්න | App එකේ ඉඳන් report එකට diagram එකක් අඳින්න. Storage භාවිත වන තැන් ලකුණු කරන්න. |
| Wed 30 Dec | OLTP සහ OLAP වෙන් කරන්න | එක booking එකක් වෙනස් කරන query එකත් දවසේ summary query එකත් පැහැදිලි කරන්න. |
| Thu 31 Dec | Row එකේ grain එක තීරණය කරන්න | එකම booking එකට events දෙකක් දාලා event ID එකක් අවශ්‍ය ඇයි කියන්න. |
| Fri 1 Jan | Report එක හදන්න | Status එක අනුව COUNT ලියන්න. අතින් ගණනය කළ උත්තරයට සසඳන්න. |
| Sat 2 Jan | අලුත් data එකකින් තනියම පරීක්ෂා කරන්න | අලුත් booking එකක් සහ duplicate event එකක් දාන්න. වැරදි count එකක් ආවොත් හේතුව හොයන්න. |

### පළමු lab එක · මේසයක්, කඩදාසියක් හෝ Obsidian ඇති

එකම දවසේ සිදුවීම්. එක් status change එකකට එක් event එකයි.

| Event | Booking | Time | Status |
|---|---|---|---|
| E1 | 101 | 09:00 | CONFIRMED |
| E2 | 102 | 10:00 | CONFIRMED |
| E3 | 101 | 14:00 | CANCELLED |

1. රෑ 12ට එක් booking එකකට අන්තිම status එක විතරක් පෙන්වන table එක ලියන්න.
2. අද CONFIRMED වුණු bookings කීයද? දවස අවසානයේ CONFIRMED තත්ත්වයේ තියෙන්නේ කීයද?
3. 101 cancel වෙන්න ගිය කාලය හොයන්න. අන්තිම status එක විතරක් තිබුණා නම් අවශ්‍ය තොරතුරු මොනවාද?
4. අලුත් උදාහරණයක් හදලා මේ ප්‍රශ්න තුන තනියම විසඳන්න.

<details>
<summary>උත්සාහ කළාට පස්සේ පිළිතුරු බලන්න</summary>

101 CANCELLED, 102 CONFIRMED. අද confirm වුණු bookings දෙකයි. අවසානයේ confirmed එකයි. 101ට පැය පහයි. ඒ කාලය සොයන්න confirmation සහ cancellation timestamps දෙකම ඕනේ.

</details>

## සෑම පැය 3ක session එකක්ම

| මිනිත්තු | වැඩේ |
|---|---|
| 0–15 | ඊයේ කළ වැඩේ notes නැතුව නැවත කරන්න. |
| 15–45 | අද සංකල්පය එක උදාහරණයකින් ඉගෙනගන්න. |
| 45–75 | එක උදාහරණයක් එක්කම විසඳමු. |
| 75–85 | විවේකය |
| 85–150 | වෙනස් input එකක් එක්ක lab එක තනියම කරන්න. |
| 150–170 | Expected සහ actual results සසඳන්න. වැරැද්දක් හදා නැවත පරීක්ෂා කරන්න. |
| 170–180 | GitHub එකට note හෝ code එක සහ ඊළඟට පටන්ගන්න තැන ලියන්න. |

**සතිය අවසානයේ** — හදපු දේ run කරන්න හෝ පෙන්වන්න, තීරණයක් පැහැදිලි කරන්න, input එක වෙනස් කළාම result එක කලින් කියන්න. අමාරු කොටස ඊළඟ session එකේ මුලින්ම නැවත කරමු.

## සති 16ක වැඩ පිළිවෙළ

සති 16 × දවස් 6 = sessions 96. අවසාන දවස් 3 එක්ක පැය 297ක් දක්වා. කලින් කරපු sessions මේ ගණනට ඇතුළත් නැහැ.

| Week | Focus | සෙනසුරාදා පෙන්වන්න |
|---|---|---|
| 01 | Lifecycle, source systems, OLTP/OLAP | Booking timeline සහ report sketch |
| 02 | PostgreSQL, keys, joins, grouping | Country-wise report සහ test cases |
| 03 | Transactions, ACID, window functions | Failed cancellation එක rollback කරලා latest status query එක ලියන්න |
| 04 | Python, CSV, JSON, Parquet | Python script එකකින් records validate කරලා වැරදි rows වෙන් කරන්න |
| 05 | Storage, warehouse, lake, lakehouse | එක dataset එකකට storage option එකක් තෝරා cost සහ query අවශ්‍යතා පැහැදිලි කරන්න |
| 06 | Batch ingestion, incremental loads, CDC | එකම file එක දෙවරක් load කරලා counts සසඳන්න |
| 07 | ETL/ELT, star schema, SCD Type 2 | Hotel category එක වෙනස් වුණත් පරණ booking එකට අදාළ category එක හොයන්න |
| 08 | dbt, staging, data quality | Duplicate key සහ missing hotel tests fail කරලා හදන්න |
| 09 | Airflow, retries, backfill | දවසක data නැතිවුණාම alert කරලා ඒ දවස විතරක් නැවත run කරන්න |
| 10 | AWS S3 and Athena | AWS lab access තිබේ නම් cloud query එකක්, නැත්නම් local Parquet query එකක් සහ cloud design එකක් |
| 11 | Streaming and Kafka | Batch report එකට සහ live cancellation alert එකට වෙනස් අවශ්‍යතා පෙන්වන්න |
| 12 | Spark basics | PySpark sample aggregation එක PostgreSQL result එකට සසඳන්න |
| 13 | Serving, BI, ML basics | Daily report එක සහ prediction වෙලාවේ දැනගත හැකි features ලැයිස්තුවක් |
| 14 | DataOps, contracts, governance | Column එකක් rename කරද්දී test එක fail වෙන හැටි සහ sensitive fields ඉවත් කළ report එක |
| 15 | End-to-end project | New input → validated report එක command එකකින් run කරන්න |
| 16 | Portfolio and interviews | Fresh setup එකකින් demo එක run කරලා design decisions දෙකක් English වලින් පැහැදිලි කරන්න |

**19–21 April** — අතපසු වුණු lab එකක්, mock interview එකක්, final demo එකක්. කාලය අඩු වුණොත් Kafka සහ Spark ගැඹුර අඩු කරලා working pipeline එකට මුල් තැන දෙමු. AI/ML එකට මේ වටයේදී feature preparation සහ leakage ගැන මූලික හැඳින්වීමක් ලැබෙනවා.

## වීඩියෝව භාවිත කරන හැටි

මේ සති සැලැස්ම FlyOnMap සඳහා අපේ අනුවර්තනයක්. වීඩියෝවේ FoodCo කතාවේ අදාළ කොටස අවශ්‍ය සතියේදී බලන්න.

- [01:15 · පොත් දෙක](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=75s) — Fundamentals of Data Engineering ප්‍රධාන මඟපෙන්වීම. Designing Data-Intensive Applications database internals අවශ්‍ය වෙලාවට.
- [02:17 · Lifecycle](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=137s) සහ [03:44 · OLTP / OLAP](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=224s)
- [05:10 · Formats and storage](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=310s)
- [10:09 · Ingestion](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=609s)
- [13:34 · Transformation and modeling](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=814s)
- [18:39 · Serving](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=1119s)
- [20:01 · Orchestration, DataOps and governance](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=1201s)
- [23:35 · End-to-end walkthrough](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=1415s)
