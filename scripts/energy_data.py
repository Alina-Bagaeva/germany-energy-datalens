# -*- coding: utf-8 -*-
"""Central data and sources for the German energy report (cut-off 21 Dec 2026)."""

AS_OF = "21.12.2026"
AS_OF_LONG = "21 декабря 2026 г."

PALETTE = {
    "navy": "0B2545",
    "teal": "1B7F79",
    "light_teal": "E8F3F1",
    "amber": "D98E04",
    "light_amber": "FDF2DF",
    "red": "A63D40",
    "light_red": "F8E8E8",
    "grey": "5C6773",
    "light_grey": "F3F5F7",
    "mid_grey": "D8DEE5",
    "white": "FFFFFF",
}

# ---------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------
SOURCES = [
    dict(
        id=1,
        publisher="Statistisches Bundesamt (Destatis)",
        date="06.03.2026",
        title="Stromerzeugung aus Photovoltaik und Erdgas erreicht im Jahr 2025 neue Höchstwerte",
        urls=["https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/03/PD26_073_43312.html"],
    ),
    dict(
        id=2,
        publisher="Statistisches Bundesamt (Destatis) / AGEB",
        date="Stand 21.10.2026",
        title="Bruttostromerzeugung in Deutschland, 2021–2025",
        urls=["https://www.destatis.de/EN/Themes/Economic-Sectors-Enterprises/Energy/Production/Tables/gross-electricity-production.html"],
    ),
    dict(
        id=3,
        publisher="Statistisches Bundesamt (Destatis)",
        date="04.12.2026",
        title="Stromerzeugung im 3. Quartal 2026: 12,2 % mehr Strom aus erneuerbaren Energiequellen",
        urls=["https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/12/PD26_421_43312.html"],
    ),
    dict(
        id=4,
        publisher="Bundesnetzagentur (BNetzA)",
        date="05.01.2026",
        title="Bundesnetzagentur veröffentlicht Daten zum Strommarkt 2025",
        urls=["https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2026/20260105_Smard.htm"],
    ),
    dict(
        id=5,
        publisher="Bundesnetzagentur (BNetzA)",
        date="08.01.2026",
        title="Ausbau Erneuerbarer Energien 2025",
        urls=["https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2026/20260108_EEG.html"],
    ),
    dict(
        id=6,
        publisher="BDEW",
        date="28.10.2026",
        title="BDEW-Strompreisanalyse Herbst 2026",
        urls=["https://www.bdew.de/service/daten-und-grafiken/bdew-strompreisanalyse/"],
    ),
    dict(
        id=7,
        publisher="BDEW",
        date="Stand 10/2026",
        title="Strompreis: Fragen und Antworten zur Zusammensetzung",
        urls=["https://www.bdew.de/presse/pressemappen/strompreis/"],
    ),
    dict(
        id=8,
        publisher="Eurostat",
        date="05.05.2026",
        title="EU household electricity prices stable in 2025",
        urls=["https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260505-1"],
    ),
    dict(
        id=9,
        publisher="Umweltbundesamt (UBA), AGEE-Stat",
        date="2026",
        title="Erneuerbare Energien in Zahlen sowie „Erneuerbare Energien in Deutschland: Wachstum 2025 verhalten“",
        urls=[
            "https://www.umweltbundesamt.de/themen/klima-energie/erneuerbare-energien/erneuerbare-energien-in-zahlen",
            "https://www.umweltbundesamt.de/themen/erneuerbare-energien-in-deutschland-wachstum-2025",
            "https://www.umweltbundesamt.de/indikator-anteil-erneuerbare-am-0",
        ],
    ),
    dict(
        id=10,
        publisher="BMUKN / Umweltbundesamt (UBA)",
        date="14.03.2026",
        title="Treibhausgasdaten zeigen: Klimaschutz braucht neuen Schub",
        urls=["https://www.bundesumweltministerium.de/pressemitteilung/treibhausgasdaten-zeigen-klimaschutz-braucht-neuen-schub"],
    ),
    dict(
        id=11,
        publisher="Expertenrat für Klimafragen (Expert Council on Climate Change)",
        date="18.05.2026",
        title="Prüfbericht zur Berechnung der deutschen Treibhausgasemissionen für das Jahr 2025 und zu den Projektionsdaten 2026",
        urls=["https://expertenrat-klima.de/publikationen/pruefbericht-zur-berechnung-der-deutschen-treibhausgasemissionen-fuer-das-jahr-2025-und-zu-den-projektionsdaten-2026"],
    ),
    dict(
        id=12,
        publisher="Bundesnetzagentur (BNetzA) / Clean Energy Wire",
        date="16–17.12.2026",
        title="Versorgungssicherheitsmonitoring Strom 2026; Regulator warns German backup capacity needs swift implementation",
        urls=[
            "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2026/20261216_VSM.html",
            "https://www.cleanenergywire.org/news/regulator-warns-german-backup-capacity-needs-swift-implementation-guarantee-supply-security",
        ],
    ),
    dict(
        id=13,
        publisher="Übertragungsnetzbetreiber (ÜNB)",
        date="16.03.2026",
        title="ÜNB veröffentlichen zweiten Entwurf des NEP 2037/2045 (2025)",
        urls=["https://www.netzentwicklungsplan.de/nachrichten/uenb-veroeffentlichen-zweiten-entwurf-des-nep-20372045-2025"],
    ),
    dict(
        id=14,
        publisher="BMWK / BMWE",
        date="2025",
        title="Monitoring der Energiewende: Ergebnisse und Schlussfolgerungen",
        urls=["https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Infografiken/Schlaglichter-der-Wirtschaftspolitik/2025/11/03-download-energiewende.pdf?__blob=publicationFile&v=4"],
    ),
    dict(
        id=15,
        publisher="Bundesrepublik Deutschland",
        date="aktuell",
        title="Gesetz zur Reduzierung und zur Beendigung der Kohleverstromung (KVBG), § 4 Zielniveau und Zieldaten",
        urls=["https://www.gesetze-im-internet.de/kvbg/__4.html"],
    ),
    dict(
        id=16,
        publisher="Deutscher Bundestag / BMWK",
        date="2022–2026",
        title="Schließung von Braunkohlegruben (Entschädigung 4,35 Mrd. €); Strukturstärkungsgesetz Kohleregionen (bis 40 Mrd. €)",
        urls=[
            "https://www.bundestag.de/presse/hib/kurzmeldungen-1125926",
            "https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Textsammlungen/Wirtschaft/strukturstaerkungsgesetz-kohleregionen",
        ],
    ),
    dict(
        id=17,
        publisher="BASE / IAEA",
        date="2026",
        title="The nuclear phase-out in Germany; Country Nuclear Power Profiles: Germany",
        urls=[
            "https://www.base.bund.de/en/nuclear-safety/nuclear-phase-out/nuclear-phase-out_content.html",
            "https://cnpp.iaea.org/public/countries/DE/profile/highlights",
        ],
    ),
    dict(
        id=18,
        publisher="KENFO / Deutscher Bundestag / BMWi / Europäische Kommission",
        date="2016–2026",
        title="KENFO-Pressemappe 2026; Bericht zum Rückbau von Atomkraftwerken; Expertenkommission Kernenergie; EU-Beihilfeverfahren zur Atomausstiegs-Entschädigung",
        urls=[
            "https://www.kenfo.de/presse-medien",
            "https://www.bundestag.de/presse/hib/kurzmeldungen-1238284",
            "https://www.bmwk.de/Redaktion/DE/Downloads/B/bericht-der-expertenkommission-kernenergie.pdf?__blob=publicationFile&v=11",
            "https://ec.europa.eu/competition/state_aid/cases1/202438/SA_53625_1096.pdf",
        ],
    ),
    dict(
        id=19,
        publisher="Energie & Management",
        date="12.01.2026",
        title="Direkt-Ausgaben für Ökostrom sinken unter 20 Milliarden",
        urls=["https://www.energie-und-management.de/nachrichten/recht/detail//direkt-ausgaben-fuer-oekostrom-sinken-unter-20-milliarden-347339"],
    ),
    dict(
        id=20,
        publisher="pv magazine",
        date="26.10.2026 / 06.11.2026",
        title="EEG-Finanzierungsbedarf 2027: 17,5 Mrd. €; 2026 rund 4,2 Mrd. € weniger Bedarf als geplant",
        urls=[
            "https://www.pv-magazine.de/2026/10/26/uebertragungsnetzbetreiber-erwarten-175-milliarden-euro-eeg-finanzierungsbedarf-fuer-2027/",
            "https://www.pv-magazine.de/2026/11/06/42-milliarden-euro-weniger-haushaltsbelastung-durch-eeg-anlagen-als-geplant/",
        ],
    ),
    dict(
        id=21,
        publisher="Deutscher Bundestag / BDEW",
        date="12.11.2026",
        title="Bundeszuschuss zu Übertragungsnetzkosten für 2027 bis 2029 festgelegt; BDEW-Strompreis",
        urls=[
            "https://www.bundestag.de/dokumente/textarchiv/2026/kw46-de-uebertragungsnetzkosten-1232592",
            "https://www.bdew.de/presse/pressemappen/strompreis/",
        ],
    ),
    dict(
        id=22,
        publisher="pv magazine / Europäische Kommission",
        date="02.09.2026",
        title="EU-Kommission genehmigt bis zu 35,2 Milliarden Euro für den deutschen Kapazitätsmechanismus",
        urls=["https://www.pv-magazine.de/2026/09/02/eu-kommission-genehmigt-bis-zu-352-milliarden-euro-fuer-deutschen-kapazitaetsmechanismus/"],
    ),
    dict(
        id=23,
        publisher="BDEW",
        date="Stand 05/2026",
        title="Die Energieversorgung 2025",
        urls=["https://www.bdew.de/media/documents/Die_Energieversorgung_2025_Update_FINAL.pdf"],
    ),
    dict(
        id=24,
        publisher="Bundesnetzagentur (BNetzA)",
        date="03.01.2024",
        title="Bundesnetzagentur veröffentlicht Daten zum Strommarkt 2023",
        urls=["https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2024/20240103_SMARD.html"],
    ),
    dict(
        id=25,
        publisher="SMARD / Bundesnetzagentur",
        date="21.10.2026",
        title="Der Strommarkt im 3. Quartal 2026: Mehr Erzeugung und Exporte",
        urls=["https://www.smard.de/page/home/topic-article/444/221702/mehr-erzeugung-und-exporte"],
    ),
    dict(
        id=26,
        publisher="Deutscher Bundestag / Tagesspiegel Background",
        date="2026",
        title="Soziale Absicherung beim Kohleausstieg (überfällige Evaluierung 2026); Kohleausstieg (RWE hält an 2030 fest)",
        urls=[
            "https://www.bundestag.de/presse/hib/kurzmeldungen-1233438",
            "https://background.tagesspiegel.de/tag/kohleausstieg",
        ],
    ),
    dict(
        id=27,
        publisher="Bundesrepublik Deutschland",
        date="aktuell",
        title="Gesetz für den Ausbau erneuerbarer Energien (EEG), § 1 Ziel des Gesetzes",
        urls=["https://www.gesetze-im-internet.de/eeg_2014/__1.html"],
    ),
    dict(
        id=28,
        publisher="Deutscher Bundestag / BMWE",
        date="08/2026 / 12/2026",
        title="Der Regierungsentwurf zum EEG 2027; EEG-Novelle, Netzpaket und Stromnetzausbau-Gesetz beschlossen",
        urls=[
            "https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Downloads/Gesetz/2026/20260825-anlage-regierungsentwurf-eeg-2027.pdf?__blob=publicationFile&v=4",
            "https://www.bundestag.de/dokumente/textarchiv/2026/kw50-de-energiepolitik-1243970",
        ],
    ),
    dict(
        id=29,
        publisher="Bundesnetzagentur (BNetzA)",
        date="09.10.2025",
        title="Versorgungsunterbrechungen Strom in 2024 gegenüber Vorjahr gesunken",
        urls=["https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20251009_Saidi_Strom.html"],
    ),
    dict(
        id=30,
        publisher="Bundesnetzagentur (BNetzA) / BNE",
        date="03.11.2026",
        title="StromVKG – Ergebnisse der ersten Ausschreibung für Langzeitkapazitäten; StromVKG: Neue Kapazitäten teurer Strom",
        urls=[
            "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2026/20261103_StromVKG.html",
            "https://www.bne-online.de/stromvkg-neue-kapazitaeten-teurer-strom/",
        ],
    ),
    dict(
        id=31,
        publisher="Bundesnetzagentur (BNetzA)",
        date="22.05.2026",
        title="Bundesnetzagentur bestätigt Netzreservebedarf für den Winter 2026/2027",
        urls=["https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2026/20260522_Netzreserve.html"],
    ),
    dict(
        id=32,
        publisher="Bundesregierung",
        date="03.09.2026",
        title="Für eine verlässliche Stromversorgung – auch in Zukunft",
        urls=["https://www.bundesregierung.de/breg-de/bundesregierung/bundeskanzleramt/stromversorgungssicherheit-2430320"],
    ),
    dict(
        id=33,
        publisher="Bundesnetzagentur (BNetzA)",
        date="aktuell",
        title="Ehemalige EEG-Umlagepflichten und Leitfäden zur Eigenversorgung: Absenkung/Abschaffung der EEG-Umlage",
        urls=["https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Aufsicht/EhemaligeEEGUmlageEigenversorg/start.html"],
    ),
]

SRC_BY_ID = {s["id"]: s for s in SOURCES}


def cite(*ids):
    return "[" + ", ".join(str(i) for i in ids) + "]"


# ---------------------------------------------------------------------------
# Core data
# ---------------------------------------------------------------------------
YEARS = [2021, 2022, 2023, 2024, 2025]

GROSS_TOTAL = [592.8, 578.9, 511.3, 503.2, 509.8]
GROSS_MIX = {
    "Бурый уголь": [110.1, 116.2, 86.3, 78.8, 74.1],
    "Каменный уголь": [54.6, 63.7, 38.5, 26.9, 29.4],
    "Природный газ": [90.3, 79.1, 76.6, 81.6, 87.3],
    "Атомная энергия": [69.1, 34.7, 7.2, 0.0, 0.0],
    "ВИЭ": [239.7, 255.5, 275.1, 288.1, 291.5],
    "Прочие": [29.0, 29.7, 27.6, 27.8, 27.5],
}
GROSS_COAL = [164.7, 179.9, 124.8, 105.7, 103.5]
GROSS_SHARES_2025 = {
    "Бурый уголь": 14.5,
    "Каменный уголь": 5.8,
    "Природный газ": 17.1,
    "Атомная энергия": 0.0,
    "ВИЭ": 57.2,
    "Прочие": 5.4,
}

BALANCE = {
    "gross_2024": 503.2,
    "gross_2025": 509.8,
    "net_import_2024": 26.3,
    "net_import_2025": 19.4,
    "gross_consumption_2024": 529.5,
    "gross_consumption_2025": 529.2,
    "net_feedin_2024": 432.1,
    "net_feedin_2025": 438.2,
    "available_2024": 458.4,
    "available_2025": 457.6,
    "import_2024": 81.7,
    "import_2025": 79.6,
    "export_2024": 55.4,
    "export_2025": 60.2,
    "re_share_2024": 54.4,
    "re_share_2025": 55.1,
}

Q3_2026 = {
    "generation": 109.1,
    "generation_2025": 98.7,
    "growth": 10.5,
    "re": 71.4,
    "re_share": 65.4,
    "re_share_2025": 64.4,
    "wind": 30.9,
    "pv": 28.8,
    "coal": 23.2,
    "coal_share": 21.3,
    "coal_growth": 15.8,
    "gas": 10.9,
    "gas_share": 10.0,
    "gas_growth": -6.7,
    "imports": 14.9,
    "exports": 16.1,
    "net_export": 1.2,
}

FINAL_ENERGY = {"total": 23.8, "electricity": 55.1, "heat": 19.2, "transport": 8.0, "target_2030": 41.0}

CAPACITY = {
    "total_gw": 285.1,
    "re_total_gw": 211.4,
    "gas_gw": 33.5,
    "hard_coal_gw": 15.4,
    "hard_coal_reserve_gw": 6.7,
    "lignite_gw": 14.8,
    "coal_installed_gw": 30.1,
    "coal_market_gw": 23.5,
    "solar_gw": 117.0,
    "wind_onshore_gw": 68.1,
    "wind_offshore_gw": 9.5,
    "biomass_gw": 9.2,
    "re_additions_2025_gw": 21.0,
    "solar_add_2025": 16.4,
    "onshore_add_2025": 4.6,
    "offshore_add_2025": 0.3,
    "wind_permits_2025": 20.8,
    "solar_target_2030": 215.0,
    "onshore_target_2030": 115.0,
    "offshore_target_2030": 30.0,
    "solar_need": 98.0,
    "onshore_need": 46.9,
    "offshore_need": 20.5,
    "re_need_total": 165.4,
    "solar_need_per_year": 19.6,
    "onshore_need_per_year": 9.4,
    "offshore_need_per_year": 4.1,
    "need_per_year_total": 33.1,
    "add_2025_total": 21.3,
}

NUCLEAR = {
    "output": {2021: 69.1, 2022: 34.7, 2023: 7.2, 2024: 0.0, 2025: 0.0},
    "share": {2021: 11.7, 2022: 6.0, 2023: 1.4, 2024: 0.0, 2025: 0.0},
    "last_three_gw": 4.1,
    "compensation_bn": 2.4,
    "compensation_breakdown": {
        "Vattenfall": 1.425,
        "RWE": 0.88,
        "EnBW": 0.08,
        "E.ON/PreussenElektra": 0.0425,
    },
    "provisions_2025_bn": 16.2,
    "provisions_2024_bn": 17.6,
    "provisions_split": {"after_operation": 6.5, "dismantling": 4.4, "waste": 5.4},
    "kenfo_initial_bn": 24.1,
    "kenfo_assets_bn": 28.0,
    "kenfo_payout_2025_m": 823,
    "kenfo_cumulative_payout_bn": 5.3,
    "kenfo_return_2025": 6.2,
    "cost_estimate_bn": 47.5,
    "cost_estimate_year": 2014,
}

COAL = {
    "generation": {2021: 164.7, 2022: 179.9, 2023: 124.8, 2024: 105.7, 2025: 103.5},
    "share": {2021: 27.8, 2022: 31.1, 2023: 24.4, 2024: 21.0, 2025: 20.3},
    "market_capacity_2025": 23.5,
    "target_2030": 17.0,
    "target_2038": 0.0,
    "compensation_bn": 4.35,
    "compensation_split": {"RWE": 2.6, "LEAG": 1.75},
    "structural_aid_bn": 40.0,
    "q3_2026_net": 23.2,
    "q3_2026_growth": 15.8,
    "q3_2026_hard_coal_growth": 39.3,
}

PRICES = {
    "household": {2023: 47.0, 2024: 40.2, 2025: 39.6, 2026: 37.3},
    "industry_2025_small": 17.6,
    "industry_2026_small": 17.9,
    "industry_2026_medium": 14.6,
    "industry_2026_large": 13.8,
    "wholesale": {2022: 235.45, 2023: 95.18, 2024: 78.51, 2025: 89.32},
    "wholesale_q3_2026": 125.51,
    "wholesale_q3_2025": 82.76,
    "wholesale_2027_forward": 128.0,
    "wholesale_2027_forward_feb": 81.0,
    "wholesale_2026_q1": 102.17,
    "negative_hours_2025": 573,
    "negative_quarters_q3_2026": 675,
    "max_q3_2026": 740.01,
    "min_q3_2026": -19.0,
    "gas_q3_2026": 64.10,
    "gas_growth_q3_2026": 91.0,
    "household_2026_components": {"procurement": 15.4, "grid": 9.2, "taxes": 12.6},
    "household_2026_shares": {"procurement": 41, "grid": 25, "taxes": 34},
    "household_bill_2025": 1386,
    "household_bill_2026": 1306,
    "eurostat_germany_2025": 38.69,
    "eurostat_eu_2025": 32.7,
    "eurostat_ireland_2025": 40.42,
}

COSTS = {
    "eeg_total_2025_bn": 19.6,
    "eeg_payments_2025_bn": 18.5,
    "eeg_market_revenue_2025_bn": 3.9,
    "eeg_federal_2025_bn": 16.5,
    "eeg_cost_recovery_2025": 20,
    "eeg_total_2024_bn": 22.0,
    "eeg_federal_2024_bn": 18.5,
    "eeg_federal_2026_need_bn": 12.4,
    "eeg_federal_2026_budget_bn": 16.6,
    "eeg_federal_2027_need_bn": 17.5,
    "eeg_federal_2027_budget_bn": 16.5,
    "network_subsidy_2026_bn": 6.5,
    "network_subsidy_2027_29_bn": 5.525,
    "network_fee_reduction_2026_ct": 1.7,
    "grid_investment_low_bn": 365.0,
    "grid_investment_high_bn": 392.0,
    "first_auction_gw": 5.16,
    "first_auction_annual_bn": 0.8,
    "first_auction_total_bn": 12.0,
    "first_auction_years": 15,
    "first_auction_ct": 0.16,
    "first_auction_average_eur_mw": 155296,
    "first_auction_max_eur_mw": 244000,
    "capacity_market_low_bn": 0.9,
    "capacity_market_high_bn": 2.3,
    "capacity_market_ceiling_bn": 35.2,
    "capacity_market_start": 2032,
    "first_auction_share_rwe_leag": 99,
}

SECURITY = {
    "net_import_2025_twh": 19.4,
    "available_2025_twh": 457.6,
    "net_import_share_2025": 4.2,
    "net_export_q3_2026_twh": 1.2,
    "network_reserve_mw": 7407,
    "hard_coal_reserve_gw": 6.7,
    "saidi_2024_min": 11.7,
    "saidi_2023_min": 12.8,
    "ga_safe_until": 2030,
    "ga_gap_from": 2032,
    "gas_need_low_gw": 11.0,
    "gas_need_high_gw": 25.3,
    "first_auction_gw": 5.16,
    "total_auctions_gw": 11.0,
    "capacity_market_start": 2031,
}

DEMAND = {
    "actual_2025": 529.2,
    "2030_low": 600.0,
    "2030_high": 700.0,
    "2037_low": 866.0,
    "2037_high": 1087.0,
    "2045_low": 989.0,
    "2045_high": 1294.0,
    "re_2030_low": 480.0,
    "re_2030_high": 560.0,
    "re_actual": 291.5,
    "gap_low": 188.5,
    "gap_high": 268.5,
    "annual_low": 37.7,
    "annual_high": 53.7,
    "constant_2030_re": 423.4,
    "constant_gap": 131.9,
    "constant_annual": 26.4,
    "growth_2025": 3.4,
}

CLIMATE = {
    "actual_2025": 648.9,
    "target_2030": 437.9,
    "target_2040": 150.4,
    "target_2045": 0.0,
    "proj_2030": 468.4,
    "proj_2040": 253.1,
    "proj_2045": 212.5,
    "proj_2050": 228.2,
    "gap_2030": 29.8,
    "gap_2040": 102.7,
    "gap_2045": 239.3,
    "lulucf_2025": 26.9,
    "lulucf_2045": 26.7,
    "budget_2021_2030": 6199,
    "proj_budget": 6194,
    "expert_budget_over_low": 60,
    "expert_budget_over_high": 100,
    "esr_gap": 255,
    "energy_sector_2025": 189.1,
    "transport_2025": 146.3,
    "buildings_growth_2025": 3.4,
    "industry_growth_2025": -5.7,
    "needed_annual_reduction": 42,
    "climate_programme_2030": 27.1,
    "climate_programme_2040": 106.2,
    "climate_programme_cumulative": 58.9,
}

NEP_INVESTMENT = {"low": 365.0, "high": 392.0}

# Convenient labels for Excel / report
TARGET_ROWS = [
    ("Выбросы парниковых газов, % к 1990", "−48 %", "−65 %", "−88 % (2040); нетто-ноль (2045)"),
    ("ВИЭ в валовом потреблении электроэнергии", "55,1 %", "80 %", "≈100 % (2035, полит. цель)"),
    ("ВИЭ в валовом конечном потреблении энергии", "23,8 %", "41 %", "—"),
    ("Солнечная генерация, ГВт", "117", "215", "—"),
    ("Ветропарки на суше, ГВт", "68,1", "115", "—"),
    ("Ветропарки на море, ГВт", "9,5", "30", "—"),
    ("Угольная генерация: рыночная мощность", "≈23,5 ГВт", "17 ГВт", "0 (2038)"),
    ("Атомная генерация", "0 ТВт·ч", "0", "0"),
]
