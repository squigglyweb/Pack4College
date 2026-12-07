# Pack4College

School-by-school packing lists for pack4college.com, built from each school's own housing rules.

Everything here is a **sample**. Nothing is live on pack4college.com yet.

## What is in `src/`

| File | What it does |
|---|---|
| `gen.py` | The college page template, plus Clemson, App State, UNC Charlotte and Texas A&M |
| `gen_nc.py`, `gen_nc2.py`, `gen_nc3.py`, `gen_chowan.py` | North Carolina schools and Chowan |
| `gen_sc.py`, `gen_va.py`, `gen_tn.py`, `gen_ga.py`, `gen_al.py`, `gen_ky.py`, `gen_wv.py`, `gen_ms.py`, `gen_fl.py`, `gen_la.py`, `gen_ar.py`, `gen_ok.py`, `gen_mo.py`, `gen_tx.py`, `gen_nm.py`, `gen_ks.py`, `gen_co.py`, `gen_ne.py`, `gen_ia.py`, `gen_sd.py`, `gen_mn.py`, `gen_wi.py`, `gen_nd.py`, `gen_il.py`, `gen_mi.py`, `gen_in.py`, `gen_oh.py`, `gen_pa.py`, `gen_ny.py`, `gen_nj.py`, `gen_md.py`, `gen_de.py`, `gen_ct.py`, `gen_ma.py`, `gen_ri.py`, `gen_vt.py`, `gen_nh.py`, `gen_me.py`, `gen_dc.py`, `gen_az.py`, `gen_nv.py`, `gen_ut.py`, `gen_id.py`, `gen_mt.py`, `gen_wy.py`, `gen_or.py`, `gen_wa.py`, `gen_ak.py`, `gen_hi.py`, `gen_ca.py` | One script per state, each writing that state's college pages into its folder |
| `gen_state.py` | The North Carolina comparison page |
| `gen_trade.py` | The trade school template, plus UTI Mooresville, Houston, Dallas, San Antonio, Exton, Avondale, Orlando and Miramar, Tulsa Welding School Atlanta, Jacksonville, Tulsa, Houston and Dallas, and Escoffier Austin and Boulder |
| `gen_banned.py` | The "what colleges ban most often" guide and chart |
| `gen_home.py` | Fills the homepage school finder (search, state map, state lists) from every built page. Run it last. `P4C_MODE=site python3 gen_home.py` builds the links for the real site |
| `collect.py` | Tallies rules across every school for the chart |
| `jmu-packing-list.html` | The hand-built JMU page. Every other page takes its styles from this file |
| `p4c-homepage.html` | The homepage, hand-built |
| `nc/`, `sc/`, `va/`, `tn/`, `ga/`, `al/`, `ky/`, `wv/`, `ms/`, `fl/`, `la/`, `ar/`, `ok/`, `mo/`, `tx/`, `nm/`, `ks/`, `co/`, `ne/`, `ia/`, `sd/`, `mn/`, `wi/`, `nd/`, `il/`, `mi/`, `in/`, `oh/`, `pa/`, `ny/`, `nj/`, `md/`, `de/`, `ct/`, `ma/`, `ri/`, `vt/`, `nh/`, `me/`, `dc/`, `az/`, `nv/`, `ut/`, `id/`, `mt/`, `wy/`, `or/`, `wa/`, `ak/`, `hi/`, `ca/` | College and trade school pages produced by the scripts above, one folder per state |
| other `.html` files | Guides and trade school pages produced by the scripts above |

## Rebuilding pages

Run a script from inside `src/`, for example `python3 gen.py`. Each one rewrites its own `.html` files. College pages go into the folder for their state.

## Rules for the content

- Every fact comes from the school's own pages, linked at the bottom of each page.
- Where a school does not say, the page says so. Where its pages disagree, both versions are shown.
- Facts were pulled by an automated reader and need a human spot-check before going live.
- Pack4College's founder works for Collegiate Housing Services. Any page that recommends CHS says so.
