---
title: From workbook to lakehouse: a medallion layout for tax data
date: 2026-11-02
topic: tax-tech
deck: Bronze, silver and gold are not just data engineering jargon. They map neatly onto how a tax team already thinks about source, adjusted and reported numbers.
---

A medallion layout separates data into three layers. For tax, they line up with work the team already does.

### Bronze: what the systems said

Raw extracts from the ERP and consolidation tools, loaded as they arrive and never edited. This is your audit trail.

### Silver: cleaned and mapped

Entity codes standardised, accounts mapped to tax categories, currencies converted with documented rates.

### Gold: what you report

Tables shaped for one purpose each: the provision, the CbC report, GloBE computations, TP margin testing. Reports read only from here.

The benefit is not speed. It is that every reported number can be traced back, layer by layer, to a system extract.
