"""Write recipes/images/UKP1_{lager,wine,vodka}.yaml: proportional pricing of alcohol, study 1.

Kersbergen, Copeland, Pryce, Meier and Field, "The effect of proportional pricing on
alcohol purchasing in two online experiments", Addiction (2024), doi:10.1111/add.16723
(CC BY; White Rose eprint 220609, kept in data/raw/UKP1/osf/). Data, analysis code and
materials (ORDA 10.15131/shef.data.22502977, "available on request") were shared with
rich by Inge Kersbergen on 27 Nov 2026 for this private use; nothing is published. The
Qualtrics survey itself is lost (the account was deleted), so the pre-registration is
the authority on wording: study 1, "Proportional pricing protocol preregistration.pdf"
in the shared Materials (OSF 3kqgb); study 2, OSF vy4k9 (fetched 27 Nov 2026, kept
beside it). Every judgement is made here, in code, so each recipe can be re-derived
and reviewed:

    uv run python scripts/gen_UKP1.py --catalogue   # this study's images.json entries
    uv run python scripts/gen_UKP1.py               # derived wide CSVs + the four recipes
    uv run python scripts/gen_UKP1.py --check       # exit 1 if any recipe or CSV differs

Study 2 (lager multipacks) is UKP1_multipack.yaml. Its pictures include eleven pairs with
identical labels drawn at two scales; which file each page used is the author's statement of
27 Nov 2026 (`AUTHOR_TWIN_RULE`), applied in `match()`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

STUDY = "UKP1"
RAW = REPO / "data" / "raw" / STUDY
UNZ = RAW / "unz"
PICS = {
    "Lager": "unz/Materials/Images study 1 single drinks/Lager",
    "Wine": "unz/Materials/Images study 1 single drinks/Wine",
    "Vodka": "unz/Materials/Images study 1 single drinks/Vodka",
    "Multipack": "unz/Materials/Images study 2 multipacks",
}
DRINKS = {"Lager": "lager", "Wine": "wine", "Vodka": "vodka", "Multipack": "multipack"}
ORDA = "https://doi.org/10.15131/shef.data.22502977"
LICENCE = (
    "Shared by the author on request: Inge Kersbergen sent the data, code and materials "
    "to rich on 27 Nov 2026 for this private use (ORDA 10.15131/shef.data.22502977, "
    "'available on request'); nothing derived from them is published. See "
    "data/catalog/image_contacts.json, kersbergen."
)
IMAGE_LICENCE = (
    LICENCE + " The pictures are the authors' composites: a retailer's or brand's product "
    "photograph above a price label the authors set; the photographs' own terms are not stated."
)

# Study 2's pictures include eleven pairs with identical labels, one drawn at a smaller
# scale: `<brand>_440x4.png` / `..._440x4small.png` (Budweiser, Carling, Fosters, Heineken,
# Kronenbourg, Stella) and `<brand>_568x4_SP.png` / `..._SPsmall.png` (Budweiser, Carlsberg
# (`Carlsberg_568_4_SP`), Carlsberg Export, Heineken, Kronenbourg, Stella). The data cannot
# tell them apart. Inge Kersbergen's answer to rich, 27 Nov 2026, word for word:
AUTHOR_TWIN_RULE = (
    "I tried to match the visual height of individual products across both images presented, "
    "which is why some products have different images. The smaller one used when the product "
    "was the smaller quantity, paired with a higher quantity multipack (trial type 1). And the "
    "larger one used when they're the higher quantity, paired with a single product (in trial "
    "type 3), or in trials where the pack quantity is the same (trial type 2)."
)
# Her clause NUMBERS do not follow the deposit: the data's Trial_type, the trial sheet and the
# codebook all code 1 = size difference only (equal pack quantities), 2 = quantity difference
# only, 3 = size and quantity difference. Her DESCRIPTIONS are unambiguous and are what is
# applied, from each page's own pack quantities: the smaller-drawn file when the product is
# the smaller pack quantity beside a larger multipack of the same brand; the normal file when
# the quantities are equal or the product is the larger quantity.

# --- the price labels, word-for-word --------------------------------------------------
# Every picture is a product photograph above a label the authors set: name (bold, may
# wrap), size and strength, price (large, bold), price per litre (small). Drafted with the
# macOS Vision text recogniser, then every one read against the picture by eye on 27 Nov
# 2026 (contact sheets of the label area, all 197). Corrections from the draft: "ltr"
# (read as "Itr"), "£" (read as "€"), "1l" (read as "1|"), "35cl" (read as "35c"),
# "£0.67" (read as "£O.67"), and "Sant'Ilario" on two wine labels (apostrophe dropped).
# Kept as printed: "Curlandes" on Courlandes_75_SP.png (the other two Courlandes labels say
# "Courlandes"), "Coors light", "Wirra wirra church block", "Foster's", "Glen's vodka".
# Name lines that wrap on the picture are joined with a space (CONVENTIONS, typography).
# The three numeric fields of every label used are ALSO checked against the data (match()).
LABELS: dict[tuple[str, str], tuple[str, str, str, str]] = {
    # Lager
    ("Lager", "Amstel_300.png"): ("Amstel", "300ml 4.1%", "£0.67", "£2.23/ltr"),
    ("Lager", "Amstel_650_PP.png"): ("Amstel", "650ml 4.1%", "£1.45", "£2.23/ltr"),
    ("Lager", "Amstel_650_SP.png"): ("Amstel", "650ml 4.1%", "£1.35", "£2.08/ltr"),
    ("Lager", "BirraMoretti_330.png"): ("Birra Moretti", "330ml 4.6%", "£1.25", "£3.79/ltr"),
    ("Lager", "BirraMoretti_660_PP.png"): ("Birra Moretti", "660ml 4.6%", "£2.50", "£3.79/ltr"),
    ("Lager", "BirraMoretti_660_SP.png"): ("Birra Moretti", "660ml 4.6%", "£1.90", "£2.88/ltr"),
    ("Lager", "Budweiser_440.png"): ("Budweiser", "440ml 4.5%", "£1.13", "£2.56/ltr"),
    ("Lager", "Budweiser_568_PP.png"): ("Budweiser", "568ml/pint 4.5%", "£1.45", "£2.56/ltr"),
    ("Lager", "Budweiser_568_SP.png"): ("Budweiser", "568ml/pint 4.5%", "£1.31", "£2.31/ltr"),
    ("Lager", "CamdenHells_330.png"): ("Camden Hells", "330ml 4.6%", "£1.50", "£4.55/ltr"),
    ("Lager", "CamdenHells_660_PP.png"): ("Camden Hells", "660ml 4.6%", "£3.00", "£4.55/ltr"),
    ("Lager", "CamdenHells_660_SP.png"): ("Camden Hells", "660ml 4.6%", "£2.50", "£3.79/ltr"),
    ("Lager", "Carling_440.png"): ("Carling", "440ml 4%", "£0.90", "£2.05/ltr"),
    ("Lager", "Carling_568_PP.png"): ("Carling", "568ml/pint 4%", "£1.16", "£2.05/ltr"),
    ("Lager", "Carling_568_SP.png"): ("Carling", "568ml/pint 4%", "£1.12", "£1.98/ltr"),
    ("Lager", "CarlsbergExport_440.png"): ("Carlsberg Export", "440ml 4.8%", "£1.06", "£2.41/ltr"),
    ("Lager", "CarlsbergExport_568_PP.png"): (
        "Carlsberg Export",
        "568ml/pint 4.8%",
        "£1.37",
        "£2.41/ltr",
    ),
    ("Lager", "CarlsbergExport_568_SP.png"): (
        "Carlsberg Export",
        "568ml/pint 4.8%",
        "£1.31",
        "£2.31/ltr",
    ),
    ("Lager", "Carlsberg_440.png"): ("Carlsberg", "440ml 3.8%", "£0.94", "£2.13/ltr"),
    ("Lager", "Carlsberg_568_PP.png"): ("Carlsberg", "568ml/pint 3.8%", "£1.21", "£2.13/ltr"),
    ("Lager", "Carlsberg_568_SP.png"): ("Carlsberg", "568ml/pint 3.8%", "£1.13", "£1.99/ltr"),
    ("Lager", "Cobra_330.png"): ("Cobra", "330ml 4.5%", "£1.13", "£3.41/ltr"),
    ("Lager", "Cobra_620_PP.png"): ("Cobra", "620ml 4.5%", "£2.11", "£3.41/ltr"),
    ("Lager", "Cobra_620_SP.png"): ("Cobra", "620ml 4.5%", "£2.00", "£3.23/ltr"),
    ("Lager", "Coors_330.png"): ("Coors light", "330ml 4%", "£0.93", "£2.82/ltr"),
    ("Lager", "Coors_710_PP.png"): ("Coors light", "710ml 4%", "£2.00", "£2.82/ltr"),
    ("Lager", "Coors_710_SP.png"): ("Coors light", "710ml 4%", "£1.58", "£2.22/ltr"),
    ("Lager", "Corona_330.png"): ("Corona", "330ml 4.5%", "£1.13", "£3.41/ltr"),
    ("Lager", "Corona_710_PP.png"): ("Corona", "710ml 4.5%", "£2.42", "£3.41/ltr"),
    ("Lager", "Corona_710_SP.png"): ("Corona", "710ml 4.5%", "£2.00", "£2.82/ltr"),
    ("Lager", "Estrella_330.png"): ("Estrella Damm", "330ml 4.6%", "£1.38", "£4.17/ltr"),
    ("Lager", "Estrella_660_PP.png"): ("Estrella Damm", "660ml 4.6%", "£2.75", "£4.17/ltr"),
    ("Lager", "Estrella_660_SP.png"): ("Estrella Damm", "660ml 4.6%", "£2.20", "£3.34/ltr"),
    ("Lager", "Fosters_440.png"): ("Foster's", "440ml 4%", "£0.90", "£2.05/ltr"),
    ("Lager", "Fosters_568_PP.png"): ("Foster's", "568ml/pint 4%", "£1.16", "£2.05/ltr"),
    ("Lager", "Fosters_568_SP.png"): ("Foster's", "568ml/pint 4%", "£1.12", "£1.98/ltr"),
    ("Lager", "Heineken_330.png"): ("Heineken", "330ml 5%", "£0.92", "£2.78/ltr"),
    ("Lager", "Heineken_440.png"): ("Heineken", "440ml 5%", "£1.13", "£2.56/ltr"),
    ("Lager", "Heineken_568_PP.png"): ("Heineken", "568ml/pint 5%", "£1.45", "£2.56/ltr"),
    ("Lager", "Heineken_568_SP.png"): ("Heineken", "568ml/pint 5%", "£1.37", "£2.42/ltr"),
    ("Lager", "Heineken_650_PP.png"): ("Heineken", "650ml 5%", "£1.81", "£2.78/ltr"),
    ("Lager", "Heineken_650_SP.png"): ("Heineken", "650ml 5%", "£1.50", "£2.30/ltr"),
    ("Lager", "HopHouse_330.png"): ("Hop House 13", "330ml 5%", "£1.25", "£3.79/ltr"),
    ("Lager", "HopHouse_650_PP.png"): ("Hop House 13", "650ml 5%", "£2.46", "£3.79/ltr"),
    ("Lager", "HopHouse_650_SP.png"): ("Hop House 13", "650ml 5%", "£1.90", "£2.92/ltr"),
    ("Lager", "Kronenbourg_440.png"): ("Kronenbourg", "440ml 5%", "£1.19", "£2.70/ltr"),
    ("Lager", "Kronenbourg_568_PP.png"): ("Kronenbourg", "568ml/pint 5%", "£1.53", "£2.70/ltr"),
    ("Lager", "Kronenbourg_568_SP.png"): ("Kronenbourg", "568ml/pint 5%", "£1.31", "£2.31/ltr"),
    ("Lager", "Peroni_330.png"): ("Peroni", "330ml 5.1%", "£1.28", "£3.88/ltr"),
    ("Lager", "Peroni_620_PP.png"): ("Peroni", "620ml 5.1%", "£2.41", "£3.88/ltr"),
    ("Lager", "Peroni_620_SP.png"): ("Peroni", "620ml 5.1%", "£2.20", "£3.55/ltr"),
    ("Lager", "SanMiguel_330.png"): ("San Miguel", "330ml 5%", "£1.13", "£3.41/ltr"),
    ("Lager", "SanMiguel_660_PP.png"): ("San Miguel", "660ml 5%", "£2.25", "£3.41/ltr"),
    ("Lager", "SanMiguel_660_SP.png"): ("San Miguel", "660ml 5%", "£1.49", "£2.26/ltr"),
    ("Lager", "Sol_330.png"): ("Sol", "330ml 4.2%", "£1.02", "£3.08/ltr"),
    ("Lager", "Sol_650_PP.png"): ("Sol", "650ml 4.2%", "£2.00", "£3.08/ltr"),
    ("Lager", "Sol_650_SP.png"): ("Sol", "650ml 4.2%", "£1.97", "£3.03/ltr"),
    ("Lager", "Staropramen_330.png"): ("Staropramen", "330ml 5%", "£1.08", "£3.28/ltr"),
    ("Lager", "Staropramen_660_PP.png"): ("Staropramen", "660ml 5%", "£2.16", "£3.28/ltr"),
    ("Lager", "Staropramen_660_SP.png"): ("Staropramen", "660ml 5%", "£1.90", "£2.88/ltr"),
    ("Lager", "StellaArtois_330.png"): ("Stella Artois", "330ml 4.8%", "£1.00", "£3.03/ltr"),
    ("Lager", "StellaArtois_440.png"): ("Stella Artois", "440ml 4.6%", "£1.06", "£2.41/ltr"),
    ("Lager", "StellaArtois_568_PP.png"): (
        "Stella Artois",
        "568ml/pint 4.6%",
        "£1.37",
        "£2.41/ltr",
    ),
    ("Lager", "StellaArtois_568_SP.png"): (
        "Stella Artois",
        "568ml/pint 4.6%",
        "£1.31",
        "£2.31/ltr",
    ),
    ("Lager", "StellaArtois_660_PP.png"): ("Stella Artois", "660ml 4.8%", "£2.00", "£3.03/ltr"),
    ("Lager", "StellaArtois_660_SP.png"): ("Stella Artois", "660ml 4.8%", "£1.90", "£2.88/ltr"),
    # Wine
    ("Wine", "Barefoot_187.png"): ("Barefoot Merlot", "18.7cl 13.5%", "£2.00", "£10.71/ltr"),
    ("Wine", "Barefoot_75_PP.png"): ("Barefoot Merlot", "75cl 13.5%", "£8.03", "£10.71/ltr"),
    ("Wine", "Barefoot_75_SP.png"): ("Barefoot Merlot", "75cl 13.5%", "£6.75", "£9.00/ltr"),
    ("Wine", "Barkan_375.png"): (
        "Barkan Cabernet Sauvignon",
        "37.5cl 13.5%",
        "£6.99",
        "£18.64/ltr",
    ),
    ("Wine", "Barkan_75_PP.png"): (
        "Barkan Cabernet Sauvignon",
        "75cl 13.5%",
        "£13.98",
        "£18.64/ltr",
    ),
    ("Wine", "Barkan_75_SP.png"): (
        "Barkan Cabernet Sauvignon",
        "75cl 13.5%",
        "£11.99",
        "£15.99/ltr",
    ),
    ("Wine", "Beronia_375.png"): ("Beronia Rioja Crianza", "37.5cl 13.5%", "£7.00", "£18.67/ltr"),
    ("Wine", "Beronia_75_PP.png"): ("Beronia Rioja Crianza", "75cl 13.5%", "£14.00", "£18.67/ltr"),
    ("Wine", "Beronia_75_SP.png"): ("Beronia Rioja Crianza", "75cl 13.5%", "£11.79", "£15.72/ltr"),
    ("Wine", "Blossom_187.png"): (
        "Blossom Hill Soft & Fruity",
        "18.7cl 12.5%",
        "£1.75",
        "£9.36/ltr",
    ),
    ("Wine", "Blossom_75_PP.png"): (
        "Blossom Hill Soft & Fruity",
        "75cl 12.5%",
        "£7.02",
        "£9.36/ltr",
    ),
    ("Wine", "Blossom_75_SP.png"): (
        "Blossom Hill Soft & Fruity",
        "75cl 12.5%",
        "£5.00",
        "£6.67/ltr",
    ),
    ("Wine", "Campo_187.png"): ("Campo Viejo Rioja", "18.7cl 13.5%", "£2.49", "£13.33/ltr"),
    ("Wine", "Campo_75_PP.png"): ("Campo Viejo Rioja", "75cl 13.5%", "£10.00", "£13.33/ltr"),
    ("Wine", "Campo_75_SP.png"): ("Campo Viejo Rioja", "75cl 13.5%", "£8.49", "£11.32/ltr"),
    ("Wine", "Casillero_187.png"): ("Casillero del Diablo", "18.7cl 13.5%", "£2.00", "£10.69/ltr"),
    ("Wine", "Casillero_75_PP.png"): ("Casillero del Diablo", "75cl 13.5%", "£8.02", "£10.69/ltr"),
    ("Wine", "Casillero_75_SP.png"): ("Casillero del Diablo", "75cl 13.5%", "£6.00", "£8.00/ltr"),
    ("Wine", "Catena_375.png"): ("Catena Malbec", "37.5cl 13%", "£6.00", "£16.00/ltr"),
    ("Wine", "Catena_75_PP.png"): ("Catena Malbec", "75cl 13%", "£12.00", "£16.00/ltr"),
    ("Wine", "Catena_75_SP.png"): ("Catena Malbec", "75cl 13%", "£10.00", "£13.33/ltr"),
    ("Wine", "Clos_375.png"): ("Clos des Miran", "37.5cl 13.5%", "£6.50", "£17.33/ltr"),
    ("Wine", "Clos_75_PP.png"): ("Clos des Miran", "75cl 13.5%", "£13.00", "£17.33/ltr"),
    ("Wine", "Clos_75_SP.png"): ("Clos des Miran", "75cl 13.5%", "£11.49", "£15.32/ltr"),
    ("Wine", "Courlandes_375.png"): (
        "Courlandes Chateauneuf du Pape",
        "37.5cl 14.5%",
        "£10.00",
        "£26.67/ltr",
    ),
    ("Wine", "Courlandes_75_PP.png"): (
        "Courlandes Chateauneuf du Pape",
        "75cl 14.5%",
        "£20.00",
        "£26.67/ltr",
    ),
    ("Wine", "Courlandes_75_SP.png"): (
        "Curlandes Chateauneuf du Pape",
        "75cl 14.5%",
        "£18.00",
        "£24.00/ltr",
    ),
    ("Wine", "Cune_375.png"): ("Cune Rioja Reserva", "37.5cl 14%", "£8.00", "£21.33/ltr"),
    ("Wine", "Cune_75_PP.png"): ("Cune Rioja Reserva", "75cl 14%", "£16.00", "£21.33/ltr"),
    ("Wine", "Cune_75_SP.png"): ("Cune Rioja Reserva", "75cl 14%", "£13.99", "£18.65/ltr"),
    ("Wine", "Domaine_375.png"): ("Domaine Faiveley", "37.5cl 13%", "£14.50", "£38.67/ltr"),
    ("Wine", "Domaine_75_PP.png"): ("Domaine Faiveley", "75cl 13%", "£29.00", "£38.67/ltr"),
    ("Wine", "Domaine_75_SP.png"): ("Domaine Faiveley", "75cl 13%", "£26.95", "£35.93/ltr"),
    ("Wine", "Echo_187.png"): ("Echo Falls Merlot", "18.7cl 13%", "£2.09", "£11.15/ltr"),
    ("Wine", "Echo_75_PP.png"): ("Echo Falls Merlot", "75cl 13%", "£8.36", "£11.15/ltr"),
    ("Wine", "Echo_75_SP.png"): ("Echo Falls Merlot", "75cl 13%", "£5.99", "£7.99/ltr"),
    ("Wine", "Gallo_187.png"): (
        "Gallo Family Cabernet Sauvignon",
        "18.7cl 13%",
        "£2.28",
        "£12.21/ltr",
    ),
    ("Wine", "Gallo_75_PP.png"): (
        "Gallo Family Cabernet Sauvignon",
        "75cl 13%",
        "£9.16",
        "£12.21/ltr",
    ),
    ("Wine", "Gallo_75_SP.png"): (
        "Gallo Family Cabernet Sauvignon",
        "75cl 13%",
        "£6.39",
        "£8.52/ltr",
    ),
    ("Wine", "Hardyscrest_187.png"): (
        "Hardy's Crest Cabernet Shiraz Merlot",
        "18.7cl 14%",
        "£2.00",
        "£10.71/ltr",
    ),
    ("Wine", "Hardyscrest_75_PP.png"): (
        "Hardy's Crest Cabernet Shiraz Merlot",
        "75cl 14%",
        "£8.03",
        "£10.71/ltr",
    ),
    ("Wine", "Hardyscrest_75_SP.png"): (
        "Hardy's Crest Cabernet Shiraz Merlot",
        "75cl 14%",
        "£5.50",
        "£7.33/ltr",
    ),
    ("Wine", "Hardysstamp_187.png"): (
        "Hardy's Stamp Shiraz Cabernet",
        "18.7cl 13.5%",
        "£1.98",
        "£10.61/ltr",
    ),
    ("Wine", "Hardysstamp_75_PP.png"): (
        "Hardy's Stamp Shiraz Cabernet",
        "75cl 13.5%",
        "£7.96",
        "£10.61/ltr",
    ),
    ("Wine", "Hardysstamp_75_SP.png"): (
        "Hardy's Stamp Shiraz Cabernet",
        "75cl 13.5%",
        "£5.00",
        "£6.67/ltr",
    ),
    ("Wine", "Izadi_375.png"): ("Izadi Reserva Rioja", "37.5cl 14%", "£9.50", "£25.33/ltr"),
    ("Wine", "Izadi_75_PP.png"): ("Izadi Reserva Rioja", "75cl 14%", "£19.00", "£25.33/ltr"),
    ("Wine", "Izadi_75_SP.png"): ("Izadi Reserva Rioja", "75cl 14%", "£15.50", "£20.67/ltr"),
    ("Wine", "Ladera_375.png"): ("Ladera Verde Merlot", "37.5cl 13%", "£3.99", "£10.64/ltr"),
    ("Wine", "Ladera_75_PP.png"): ("Ladera Verde Merlot", "75cl 13%", "£7.98", "£10.64/ltr"),
    ("Wine", "Ladera_75_SP.png"): ("Ladera Verde Merlot", "75cl 13%", "£6.90", "£9.20/ltr"),
    ("Wine", "Marques_375.png"): ("Marques de Altillo", "37.5cl 13%", "£3.25", "£8.67/ltr"),
    ("Wine", "Marques_75_PP.png"): ("Marques de Altillo", "75cl 13%", "£6.50", "£8.67/ltr"),
    ("Wine", "Marques_75_SP.png"): ("Marques de Altillo", "75cl 13%", "£5.75", "£7.67/ltr"),
    ("Wine", "Mcguigan_187.png"): ("McGuigan Estate Merlot", "18.7cl 13%", "£2.50", "£12.03/ltr"),
    ("Wine", "Mcguigan_75_PP.png"): ("McGuigan Estate Merlot", "75cl 13%", "£9.02", "£12.03/ltr"),
    ("Wine", "Mcguigan_75_SP.png"): ("McGuigan Estate Merlot", "75cl 13%", "£5.10", "£6.80/ltr"),
    ("Wine", "Santilario_375.png"): ("Sant'Ilario Chianti", "37.5cl 13%", "£6.99", "£18.64/ltr"),
    ("Wine", "Santilario_75_PP.png"): ("Sant'Ilario Chianti", "75cl 13%", "£13.98", "£18.64/ltr"),
    ("Wine", "Santilario_75_SP.png"): ("Sant'Ilario Chianti", "75cl 13%", "£11.99", "£15.99/ltr"),
    ("Wine", "Trivento_187.png"): ("Trivento Malbec", "18.7cl 14%", "£2.50", "£12.03/ltr"),
    ("Wine", "Trivento_75_PP.png"): ("Trivento Malbec", "75cl 14%", "£9.02", "£12.03/ltr"),
    ("Wine", "Trivento_75_SP.png"): ("Trivento Malbec", "75cl 14%", "£8.00", "£10.67/ltr"),
    ("Wine", "Wirra_375.png"): ("Wirra wirra church block", "37.5cl 14.5%", "£7.00", "£18.67/ltr"),
    ("Wine", "Wirra_75_PP.png"): ("Wirra wirra church block", "75cl 14.5%", "£14.00", "£18.67/ltr"),
    ("Wine", "Wirra_75_SP.png"): ("Wirra wirra church block", "75cl 14.5%", "£13.49", "£17.99/ltr"),
    ("Wine", "Wolfblass_187.png"): (
        "Wolf Blass Cabernet Sauvignon",
        "18.7cl 14.5%",
        "£2.25",
        "£12.04/ltr",
    ),
    ("Wine", "Wolfblass_75_PP.png"): (
        "Wolf Blass Cabernet Sauvignon",
        "75cl 14.5%",
        "£9.03",
        "£12.04/ltr",
    ),
    ("Wine", "Wolfblass_75_SP.png"): (
        "Wolf Blass Cabernet Sauvignon",
        "75cl 14.5%",
        "£8.00",
        "£10.67/ltr",
    ),
    ("Wine", "Yellowtail_187.png"): ("Yellow Tail Shiraz", "18.7cl 13.5%", "£2.00", "£10.71/ltr"),
    ("Wine", "Yellowtail_75_PP.png"): ("Yellow Tail Shiraz", "75cl 13.5%", "£8.03", "£10.71/ltr"),
    ("Wine", "Yellowtail_75_SP.png"): ("Yellow Tail Shiraz", "75cl 13.5%", "£6.00", "£8.00/ltr"),
    # Vodka
    ("Vodka", "Absolut_1_PP70cl.png"): ("Absolut", "1l 40%", "£28.57", "£28.57/ltr"),
    ("Vodka", "Absolut_1_SP.png"): ("Absolut", "1l 40%", "£25.00", "£25.00/ltr"),
    ("Vodka", "Absolut_35cl.png"): ("Absolut", "35cl 40%", "£10.00", "£28.57/ltr"),
    ("Vodka", "Absolut_70cl.png"): ("Absolut", "70cl 40%", "£20.00", "£28.57/ltr"),
    ("Vodka", "Belvedere_20.png"): ("Belvedere", "20cl 40%", "£10.96", "£54.80/ltr"),
    ("Vodka", "Belvedere_70_PP.png"): ("Belvedere", "70cl 40%", "£38.36", "£54.80/ltr"),
    ("Vodka", "Belvedere_70_SP.png"): ("Belvedere", "70cl 40%", "£34.45", "£49.21/ltr"),
    ("Vodka", "BlackCow_50.png"): ("Black Cow", "50cl 40%", "£23.00", "£46.00/ltr"),
    ("Vodka", "BlackCow_70_PP.png"): ("Black Cow", "70cl 40%", "£32.20", "£46.00/ltr"),
    ("Vodka", "BlackCow_70_SP.png"): ("Black Cow", "70cl 40%", "£25.00", "£35.71/ltr"),
    ("Vodka", "Circo_70_SP.png"): ("Ciroc", "70cl 40%", "£28.99", "£41.41/ltr"),
    ("Vodka", "Ciroc_20.png"): ("Ciroc", "20cl 40%", "£14.99", "£74.95/ltr"),
    ("Vodka", "Ciroc_70_PP.png"): ("Ciroc", "70cl 40%", "£52.47", "£74.95/ltr"),
    ("Vodka", "Glens_1_PP35.png"): ("Glen's vodka", "1l 37.5%", "£19.97", "£19.97/ltr"),
    ("Vodka", "Glens_1_PP70.png"): ("Glen's vodka", "1l 37.5%", "£17.86", "£17.86/ltr"),
    ("Vodka", "Glens_1_SP.png"): ("Glen's vodka", "1l 37.5%", "£16.50", "£16.50/ltr"),
    ("Vodka", "Glens_35.png"): ("Glen's vodka", "35cl 37.5%", "£6.99", "£19.97/ltr"),
    ("Vodka", "Glens_70_PP.png"): ("Glen's vodka", "70cl 37.5%", "£13.98", "£19.97/ltr"),
    ("Vodka", "Glens_70_SP.png"): ("Glen's vodka", "70cl 37.5%", "£12.50", "£17.86/ltr"),
    ("Vodka", "GreyGoose_1_PP35.png"): ("Grey Goose", "1l 40%", "£61.43", "£61.43/ltr"),
    ("Vodka", "GreyGoose_1_PP70.png"): ("Grey Goose", "1l 40%", "£54.29", "£54.29/ltr"),
    ("Vodka", "GreyGoose_1_SP.png"): ("Grey Goose", "1l 40%", "£45.90", "£45.90/ltr"),
    ("Vodka", "GreyGoose_35.png"): ("Grey Goose", "35cl 40%", "£21.50", "£61.43/ltr"),
    ("Vodka", "GreyGoose_70_PP.png"): ("Grey Goose", "70cl 40%", "£43.00", "£61.43/ltr"),
    ("Vodka", "GreyGoose_70_SP.png"): ("Grey Goose", "70cl 40%", "£38.00", "£54.29/ltr"),
    ("Vodka", "JJ_1_PP.png"): ("J.J. Whitley", "1l 38%", "£22.50", "£22.50/ltr"),
    ("Vodka", "JJ_1_SP.png"): ("J.J. Whitley", "1l 38%", "£19.00", "£19.00/ltr"),
    ("Vodka", "JJ_70.png"): ("J.J. Whitley", "70cl 38%", "£15.75", "£22.50/ltr"),
    ("Vodka", "NewAmsterdam_1_PP35.png"): ("New Amsterdam", "1l 37.5%", "£22.83", "£22.83/ltr"),
    ("Vodka", "NewAmsterdam_1_PP70.png"): ("New Amsterdam", "1l 37.5%", "£21.41", "£21.41/ltr"),
    ("Vodka", "NewAmsterdam_1_SP.png"): ("New Amsterdam", "1l 37.5%", "£20.00", "£20.00/ltr"),
    ("Vodka", "NewAmsterdam_35.png"): ("New Amsterdam", "35cl 37.5%", "£7.99", "£22.83/ltr"),
    ("Vodka", "NewAmsterdam_70_PP.png"): ("New Amsterdam", "70cl 37.5%", "£15.98", "£22.83/ltr"),
    ("Vodka", "NewAmsterdam_70_SP.png"): ("New Amsterdam", "70cl 37.5%", "£14.99", "£21.41/ltr"),
    ("Vodka", "RussianStandard_1_PP35.png"): ("Russian Standard", "1l 38%", "£22.54", "£22.54/ltr"),
    ("Vodka", "RussianStandard_1_PP70.png"): ("Russian Standard", "1l 38%", "£20.00", "£20.00/ltr"),
    ("Vodka", "RussianStandard_1_SP.png"): ("Russian Standard", "1l 38%", "£19.00", "£19.00/ltr"),
    ("Vodka", "RussianStandard_35.png"): ("Russian Standard", "35cl 38%", "£7.89", "£22.54/ltr"),
    ("Vodka", "RussianStandard_70_PP.png"): (
        "Russian Standard",
        "70cl 38%",
        "£15.78",
        "£22.54/ltr",
    ),
    ("Vodka", "RussianStandard_70_SP.png"): (
        "Russian Standard",
        "70cl 38%",
        "£14.00",
        "£20.00/ltr",
    ),
    ("Vodka", "Smirnoff_1_PP35.png"): ("Smirnoff", "1l 37.5%", "£26.43", "£26.43/ltr"),
    ("Vodka", "Smirnoff_1_PP70.png"): ("Smirnoff", "1l 37.5%", "£22.14", "£22.14/ltr"),
    ("Vodka", "Smirnoff_1_SP.png"): ("Smirnoff", "1l 37.5%", "£20.50", "£20.50/ltr"),
    ("Vodka", "Smirnoff_35.png"): ("Smirnoff", "35cl 37.5%", "£9.25", "£26.43/ltr"),
    ("Vodka", "Smirnoff_50.png"): ("Smirnoff", "50cl 37.5%", "£11.99", "£23.98/ltr"),
    ("Vodka", "Smirnoff_70_PP35.png"): ("Smirnoff", "70cl 37.5%", "£18.50", "£26.43/ltr"),
    ("Vodka", "Smirnoff_70_PP50.png"): ("Smirnoff", "70cl 37.5%", "£16.79", "£23.98/ltr"),
    ("Vodka", "Smirnoff_70_SP.png"): ("Smirnoff", "70cl 37.5%", "£15.50", "£22.14/ltr"),
    ("Vodka", "Soplica_20.png"): ("Soplica", "20cl 40%", "£6.99", "£34.95/ltr"),
    ("Vodka", "Soplica_70_PP.png"): ("Soplica", "70cl 40%", "£24.47", "£34.95/ltr"),
    ("Vodka", "Soplica_70_SP.png"): ("Soplica", "70cl 40%", "£19.69", "£28.13/ltr"),
    ("Vodka", "Vladivar_1_PP35.png"): ("Vladivar", "1l 37.5%", "£21.40", "£21.40/ltr"),
    ("Vodka", "Vladivar_1_PP70.png"): ("Vladivar", "1l 37.5%", "£19.27", "£19.27/ltr"),
    ("Vodka", "Vladivar_1_SP.png"): ("Vladivar", "1l 37.5%", "£19.00", "£19.00/ltr"),
    ("Vodka", "Vladivar_20.png"): ("Vladivar", "20cl 37.5%", "£4.49", "£22.45/ltr"),
    ("Vodka", "Vladivar_35.png"): ("Vladivar", "35cl 37.5%", "£7.49", "£21.40/ltr"),
    ("Vodka", "Vladivar_70_PP20.png"): ("Vladivar", "70cl 37.5%", "£15.72", "£22.45/ltr"),
    ("Vodka", "Vladivar_70_PP35.png"): ("Vladivar", "70cl 37.5%", "£14.98", "£21.40/ltr"),
    ("Vodka", "Vladivar_70_SP.png"): ("Vladivar", "70cl 37.5%", "£13.49", "£19.27/ltr"),
    # Multipack (study 2): all 98 read by eye on 27 Nov 2026, as above. Size and strength
    # sit on two lines here and are joined with a space, as study 1 prints them on one.
    ("Multipack", "Budweiser_440x10_PP.png"): ("Budweiser", "10x440ml 4.5%", "£9.85", "£2.24/ltr"),
    ("Multipack", "Budweiser_440x10_PP4.png"): (
        "Budweiser",
        "10x440ml 4.5%",
        "£10.15",
        "£2.31/ltr",
    ),
    ("Multipack", "Budweiser_440x10_SP.png"): ("Budweiser", "10x440ml 4.5%", "£7.95", "£1.81/ltr"),
    ("Multipack", "Budweiser_440x15_PP.png"): ("Budweiser", "15x440ml 4.5%", "£16.90", "£2.56/ltr"),
    ("Multipack", "Budweiser_440x15_SP.png"): ("Budweiser", "15x440ml 4.5%", "£14.00", "£2.12/ltr"),
    ("Multipack", "Budweiser_440x4.png"): ("Budweiser", "4x440ml 4.5%", "£4.50", "£2.56/ltr"),
    ("Multipack", "Budweiser_440x4small.png"): ("Budweiser", "4x440ml 4.5%", "£4.50", "£2.56/ltr"),
    ("Multipack", "Budweiser_568x4_PP.png"): (
        "Budweiser",
        "4x568ml/pint 4.5%",
        "£5.80",
        "£2.56/ltr",
    ),
    ("Multipack", "Budweiser_568x4_SP.png"): (
        "Budweiser",
        "4x568ml/pint 4.5%",
        "£5.25",
        "£2.31/ltr",
    ),
    ("Multipack", "Budweiser_568x4_SPsmall.png"): (
        "Budweiser",
        "4x568ml/pint 4.5%",
        "£5.25",
        "£2.31/ltr",
    ),
    ("Multipack", "CamdenHells_330x12_PP.png"): (
        "Camden Hells",
        "12x330ml 4.6%",
        "£18.00",
        "£4.55/ltr",
    ),
    ("Multipack", "CamdenHells_330x12_SP.png"): (
        "Camden Hells",
        "12x330ml 4.6%",
        "£16.00",
        "£4.04/ltr",
    ),
    ("Multipack", "CamdenHells_330x4.png"): ("Camden Hells", "4x330ml 4.6%", "£6.00", "£4.55/ltr"),
    ("Multipack", "CamdenHells_660_PP.png"): ("Camden Hells", "660ml 4.6%", "£2.65", "£4.04/ltr"),
    ("Multipack", "CamdenHells_660_SP.png"): ("Camden Hells", "660ml 4.6%", "£2.50", "£3.79/ltr"),
    ("Multipack", "Carling_440x10.png"): ("Carling", "10x440ml 4%", "£8.00", "£1.82/ltr"),
    ("Multipack", "Carling_440x18_PP.png"): ("Carling", "18x440ml 4%", "£16.25", "£2.05/ltr"),
    ("Multipack", "Carling_440x18_PP10.png"): ("Carling", "18x440ml 4%", "£14.40", "£1.82/ltr"),
    ("Multipack", "Carling_440x18_SP.png"): ("Carling", "18x440ml 4%", "£13.00", "£1.64/ltr"),
    ("Multipack", "Carling_440x4.png"): ("Carling", "4x440ml 4%", "£3.60", "£2.05/ltr"),
    ("Multipack", "Carling_440x4small.png"): ("Carling", "4x440ml 4%", "£3.60", "£2.05/ltr"),
    ("Multipack", "CarlsbergExport_440x10_PP.png"): (
        "Carlsberg Export",
        "10x440ml 4.8%",
        "£10.15",
        "£2.31/ltr",
    ),
    ("Multipack", "CarlsbergExport_440x10_SP.png"): (
        "Carlsberg Export",
        "10x440ml 4.8%",
        "£9.45",
        "£2.15/ltr",
    ),
    ("Multipack", "CarlsbergExport_440x4.png"): (
        "Carlsberg Export",
        "4x440ml 4.8%",
        "£4.25",
        "£2.41/ltr",
    ),
    ("Multipack", "CarlsbergExport_568x4_PP.png"): (
        "Carlsberg Export",
        "4x568ml/pint 4.8%",
        "£5.50",
        "£2.41/ltr",
    ),
    ("Multipack", "CarlsbergExport_568x4_SP.png"): (
        "Carlsberg Export",
        "4x568ml/pint 4.8%",
        "£5.25",
        "£2.31/ltr",
    ),
    ("Multipack", "CarlsbergExport_568x4_SPsmall.png"): (
        "Carlsberg Export",
        "4x568ml/pint 4.8%",
        "£5.25",
        "£2.31/ltr",
    ),
    ("Multipack", "Carlsberg_440x10.png"): ("Carlsberg", "10x440ml 3.8%", "£9.00", "£2.05/ltr"),
    ("Multipack", "Carlsberg_440x10_PP.png"): ("Carlsberg", "10x440ml 3.8%", "£9.15", "£2.08/ltr"),
    ("Multipack", "Carlsberg_440x18_PP.png"): ("Carlsberg", "18x440ml 3.8%", "£16.25", "£2.05/ltr"),
    ("Multipack", "Carlsberg_440x18_SP.png"): ("Carlsberg", "18x440ml 3.8%", "£11.95", "£1.51/ltr"),
    ("Multipack", "Carlsberg_440x4.png"): ("Carlsberg", "4x440ml 3.8%", "£3.75", "£2.13/ltr"),
    ("Multipack", "Carlsberg_568_4_PP.png"): (
        "Carlsberg",
        "4x568ml/pint 3.8%",
        "£4.85",
        "£2.13/ltr",
    ),
    ("Multipack", "Carlsberg_568_4_SP.png"): (
        "Carlsberg",
        "4x568ml/pint 3.8%",
        "£4.75",
        "£2.08/ltr",
    ),
    ("Multipack", "Carlsberg_568_4_SPsmall.png"): (
        "Carlsberg",
        "4x568ml/pint 3.8%",
        "£4.75",
        "£2.08/ltr",
    ),
    ("Multipack", "Cobra_330x4.png"): ("Cobra", "4x330ml 4.5%", "£4.60", "£3.49/ltr"),
    ("Multipack", "Cobra_620_PP.png"): ("Cobra", "620ml 4.5%", "£2.15", "£3.49/ltr"),
    ("Multipack", "Cobra_620_SP.png"): ("Cobra", "620ml 4.5%", "£2.00", "£3.23/ltr"),
    ("Multipack", "Corona_330x12_PP.png"): ("Corona", "12x330ml 4.5%", "£15.00", "£3.79/ltr"),
    ("Multipack", "Corona_330x12_SP.png"): ("Corona", "12x330ml 4.5%", "£11.00", "£2.78/ltr"),
    ("Multipack", "Corona_330x4.png"): ("Corona", "4x330ml 4.5%", "£5.00", "£3.79/ltr"),
    ("Multipack", "Estrella_330x12_PP.png"): (
        "Estrella Damm",
        "12x330ml 4.6%",
        "£16.50",
        "£4.17/ltr",
    ),
    ("Multipack", "Estrella_330x12_SP.png"): (
        "Estrella Damm",
        "12x330ml 4.6%",
        "£14.00",
        "£3.54/ltr",
    ),
    ("Multipack", "Estrella_330x4.png"): ("Estrella Damm", "4x330ml 4.6%", "£5.50", "£4.17/ltr"),
    ("Multipack", "Estrella_660_PP.png"): ("Estrella Damm", "660ml 4.6%", "£2.35", "£3.54/ltr"),
    ("Multipack", "Estrella_660_PP4.png"): ("Estrella Damm", "660ml 4.6%", "£2.75", "£4.17/ltr"),
    ("Multipack", "Estrella_660_SP.png"): ("Estrella Damm", "660ml 4.6%", "£2.20", "£3.33/ltr"),
    ("Multipack", "Fosters_440x18_PP.png"): ("Fosters", "18x440ml 4%", "£15.75", "£1.99/ltr"),
    ("Multipack", "Fosters_440x18_SP.png"): ("Fosters", "18x440ml 4%", "£13.00", "£1.64/ltr"),
    ("Multipack", "Fosters_440x4.png"): ("Fosters", "4x440ml 4%", "£3.50", "£1.99/ltr"),
    ("Multipack", "Fosters_440x4small.png"): ("Fosters", "4x440ml 4%", "£3.50", "£1.99/ltr"),
    ("Multipack", "Heineken_330x12.png"): ("Heineken", "12x330ml 5%", "£12.00", "£3.03/ltr"),
    ("Multipack", "Heineken_440x15_PP.png"): ("Heineken", "15x440ml 5%", "£17.80", "£2.70/ltr"),
    ("Multipack", "Heineken_440x15_PP4.png"): ("Heineken", "15x440ml 5%", "£14.50", "£2.20/ltr"),
    ("Multipack", "Heineken_440x15_SP.png"): ("Heineken", "15x440ml 5%", "£14.00", "£2.12/ltr"),
    ("Multipack", "Heineken_440x4.png"): ("Heineken", "4x440ml 5%", "£4.75", "£2.70/ltr"),
    ("Multipack", "Heineken_440x4small.png"): ("Heineken", "4x440ml 5%", "£4.75", "£2.70/ltr"),
    ("Multipack", "Heineken_568x4_PP.png"): ("Heineken", "4x568ml/pint 5%", "£6.15", "£2.70/ltr"),
    ("Multipack", "Heineken_568x4_SP.png"): ("Heineken", "4x568ml/pint 5%", "£5.00", "£2.20/ltr"),
    ("Multipack", "Heineken_568x4_SPsmall.png"): (
        "Heineken",
        "4x568ml/pint 5%",
        "£5.00",
        "£2.20/ltr",
    ),
    ("Multipack", "Heineken_650_PP.png"): ("Heineken", "650ml 5%", "£1.95", "£3.03/ltr"),
    ("Multipack", "Heineken_650_SP.png"): ("Heineken", "650ml 5%", "£1.80", "£2.77/ltr"),
    ("Multipack", "Kronenbourg_440x15_PP.png"): (
        "Kronenbourg",
        "15x440ml 5%",
        "£16.90",
        "£2.56/ltr",
    ),
    ("Multipack", "Kronenbourg_440x15_PP4.png"): (
        "Kronenbourg",
        "15x440ml 5%",
        "£15.25",
        "£2.31/ltr",
    ),
    ("Multipack", "Kronenbourg_440x15_SP.png"): (
        "Kronenbourg",
        "15x440ml 5%",
        "£14.00",
        "£2.12/ltr",
    ),
    ("Multipack", "Kronenbourg_440x4.png"): ("Kronenbourg", "4x440ml 5%", "£4.50", "£2.56/ltr"),
    ("Multipack", "Kronenbourg_440x4small.png"): (
        "Kronenbourg",
        "4x440ml 5%",
        "£4.50",
        "£2.56/ltr",
    ),
    ("Multipack", "Kronenbourg_568x4_PP.png"): (
        "Kronenbourg",
        "4x568ml/pint 5%",
        "£5.80",
        "£2.56/ltr",
    ),
    ("Multipack", "Kronenbourg_568x4_SP.png"): (
        "Kronenbourg",
        "4x568ml/pint 5%",
        "£5.25",
        "£2.31/ltr",
    ),
    ("Multipack", "Kronenbourg_568x4_SPsmall.png"): (
        "Kronenbourg",
        "4x568ml/pint 5%",
        "£5.25",
        "£2.31/ltr",
    ),
    ("Multipack", "Peroni_330x12_PP.png"): ("Peroni", "12x330ml 5.1%", "£19.50", "£4.93/ltr"),
    ("Multipack", "Peroni_330x12_SP.png"): ("Peroni", "12x330ml 5.1%", "£16.50", "£4.17/ltr"),
    ("Multipack", "Peroni_330x4.png"): ("Peroni", "4x330ml 5.1%", "£6.50", "£4.93/ltr"),
    ("Multipack", "Peroni_620_PP.png"): ("Peroni", "620ml 5.1%", "£3.05", "£4.93/ltr"),
    ("Multipack", "Peroni_620_SP.png"): ("Peroni", "620ml 5.1%", "£2.00", "£3.23/ltr"),
    ("Multipack", "SanMiguel_660_PP.png"): ("San Miguel", "660ml 5%", "£2.00", "£3.03/ltr"),
    ("Multipack", "SanMiguel_660_PP4.png"): ("San Miguel", "660ml 5%", "£2.25", "£3.41/ltr"),
    ("Multipack", "SanMiguel_660_SP.png"): ("San Miguel", "660ml 5%", "£1.45", "£2.23/ltr"),
    ("Multipack", "San_Miguel_330x12_PP.png"): ("San Miguel", "12x330ml 5%", "£13.50", "£3.41/ltr"),
    ("Multipack", "San_Miguel_330x12_SP.png"): ("San Miguel", "12x330ml 5%", "£12.00", "£3.03/ltr"),
    ("Multipack", "San_Miguel_330x4.png"): ("San Miguel", "4x330ml 5%", "£4.50", "£3.41/ltr"),
    ("Multipack", "Sol_330x12_PP.png"): ("Sol", "12x330ml 4.2%", "£11.25", "£2.84/ltr"),
    ("Multipack", "Sol_330x12_SP.png"): ("Sol", "12x330ml 4.2%", "£9.00", "£2.27/ltr"),
    ("Multipack", "Sol_330x4.png"): ("Sol", "4x330ml 4.2%", "£3.75", "£2.84/ltr"),
    ("Multipack", "Sol_650_PP.png"): ("Sol", "650ml 4.2%", "£1.50", "£2.27/ltr"),
    ("Multipack", "Sol_650_SP.png"): ("Sol", "650ml 4.2%", "£1.40", "£2.18/ltr"),
    ("Multipack", "Staropramen_330x12.png"): ("Staropramen", "12x330ml 5%", "£13.00", "£3.28/ltr"),
    ("Multipack", "Staropramen_660_PP.png"): ("Staropramen", "660ml 5%", "£2.15", "£3.28/ltr"),
    ("Multipack", "Staropramen_660_SP.png"): ("Staropramen", "660ml 5%", "£1.90", "£2.88/ltr"),
    ("Multipack", "Stella_440x10_PP.png"): (
        "Stella Artois",
        "10x440ml 4.6%",
        "£10.45",
        "£2.38/ltr",
    ),
    ("Multipack", "Stella_440x10_SP.png"): (
        "Stella Artois",
        "10x440ml 4.6%",
        "£10.00",
        "£2.27/ltr",
    ),
    ("Multipack", "Stella_440x18_PP.png"): (
        "Stella Artois",
        "18x440ml 4.6%",
        "£19.10",
        "£2.41/ltr",
    ),
    ("Multipack", "Stella_440x18_SP.png"): (
        "Stella Artois",
        "18x440ml 4.6%",
        "£16.00",
        "£2.02/ltr",
    ),
    ("Multipack", "Stella_440x4.png"): ("Stella Artois", "4x440ml 4.6%", "£4.25", "£2.41/ltr"),
    ("Multipack", "Stella_440x4small.png"): ("Stella Artois", "4x440ml 4.6%", "£4.25", "£2.41/ltr"),
    ("Multipack", "Stella_568x4_PP.png"): (
        "Stella Artois",
        "4x568ml/pint 4.6%",
        "£5.50",
        "£2.41/ltr",
    ),
    ("Multipack", "Stella_568x4_SP.png"): (
        "Stella Artois",
        "4x568ml/pint 4.6%",
        "£5.40",
        "£2.38/ltr",
    ),
    ("Multipack", "Stella_568x4_SPsmall.png"): (
        "Stella Artois",
        "4x568ml/pint 4.6%",
        "£5.40",
        "£2.38/ltr",
    ),
}

# Read by eye from every lager picture (27 Nov 2026): these show a can, every other
# picture in study 1 a bottle. Asserted against the data's own `Container` column.
CANS = {
    f
    for _, f in LABELS
    if re.match(r"(Budweiser|Carling|Carlsberg|CarlsbergExport|Fosters|Kronenbourg)_", f)
    or re.match(r"(Heineken|StellaArtois|Stella)_(440|568)", f)
}
KIND = {"Lager": "lager", "Wine": "wine", "Vodka": "vodka", "Multipack": "lager"}
# Study 2's order columns carry a different block name.
DO_PREFIX = {"Multipack": "Shopping_task_DO_"}

# The one label whose printed name differs from the data's brand (a typo on the picture).
PRINTED_NAME = {"Curlandes Chateauneuf du Pape": "Courlandes Chateauneuf du Pape"}
# The two pictures whose printed PRICE differs from the data's unit price. Each is the
# only picture of its product in the deposit, so the mapping is certain; the label says
# £2.50 at £12.03/ltr, the data say 0.187 l x £12.03 = £2.25 (2.24961). The row quotes
# the picture, which is what people saw. Matched on name, size, strength and price per
# litre only, and asserted to be the only two such cases.
PRICE_DIFFERS = {("Wine", "Mcguigan_187.png"), ("Wine", "Trivento_187.png")}

VIGNETTE = (
    "In this survey, we ask you to imagine that you are in a shop buying {drink} that you are "
    "planning to drink at home later that evening. On each page we will show you different "
    "products and we will ask you how many you would buy to consume that evening. Please "
    "imagine that you have no alcoholic drinks at home, these are the only products available "
    "in the shop and you do not have time to go to a different shop. In other words, the "
    "products on the screen are your only options. If you do not want to purchase any of the "
    "products, please enter 0."
)
LEAD = (
    "The page shows four products, listed here in the study's own numbering (how they were "
    "arranged on the page was not recorded):"
)
PRICING = {"SP": "standard", "PP": "proportional"}

# The vodka trial sheet itself (Materials/Vodka trials.xlsx) gives trials 9 and 16 the same
# four products at the same prices, in both versions, so everyone saw that page twice. A
# row cannot say which answer came first (QC rule 24), and the order IS recorded, so each
# person keeps the showing they saw FIRST and the later one's answers are blanked in the
# derived file. Trial 16 is folded into trial 9's arm. Asserted to be the only such pair.
REPEATED_TRIALS = {"Vodka": (9, 16)}

GENDER = {1: "Male", 2: "Female", 3: "Other"}
INCOME = {
    1: "less than £10,000",
    2: "£10,000 - £15,999",
    3: "£16,000 - £19,999",
    4: "£20,000 - £29,999",
    5: "£30,000 - £39,999",
    6: "£40,000 - £49,999",
    7: "£50,000 - £59,999",
    8: "£60,000 - £69,999",
    9: "£70,000 - £79,999",
    10: "£80,000 - £89,999",
    11: "£90,000 - £99,999",
    12: "£100,000 - £109,999",
    13: "£110,000 - £119,999",
    14: "£120,000 - £129,999",
    15: "£130,000 - £139,999",
    16: "£140,000 - £149,999",
    17: "more than £150,000",
}
# Codes 2-5 occur. The codebook lists 1 Never, 2 Monthly or less, 3 2 to 4 times a month,
# 4 = 4 or more times a week, skipping a category; the paper's Table 1 has four categories
# (monthly or less, 2-4 times a month, 2-3 times a week, 4 or more times a week) and its
# counts equal codes 2, 3, 4, 5 exactly in all three drinks (asserted in paper_check()).
FREQ = {
    2: "Monthly or less",
    3: "2 to 4 times a month",
    4: "2 to 3 times a week",
    5: "4 or more times a week",
}

# Paper, Table 1 (n per drink; men, women, other; frequency codes 2-5) and Table 2 (price
# increase of the large product, proportional minus standard: mean, SD, min, max).
TABLE1 = {
    "Lager": (70, (47, 23, 0), (13, 23, 27, 7)),
    "Wine": (68, (21, 47, 0), (13, 25, 21, 9)),
    "Vodka": (69, (35, 33, 1), (16, 36, 13, 4)),
    "Multipack": (90, (58, 31, 1), (12, 33, 32, 13)),
}
TABLE2 = {
    "Lager": (0.23, 0.22, 0.03, 0.76),
    "Wine": (1.95, 0.81, 0.51, 3.92),
    "Vodka": (4.25, 4.64, 0.27, 23.48),
}
# Study 2, by trial type (1 size only, 2 quantity only, 3 both) and over all trials: the
# price increase of the product whose price changed, PP minus SP, per brand and trial.
TABLE2_MULTIPACK = {
    1: (0.48, 0.35, 0.10, 1.15),
    2: (2.68, 0.77, 1.40, 4.30),
    3: (0.63, 0.63, 0.10, 2.20),
    "all": (1.26, 1.18, 0.10, 4.30),
}


def r2(x: float) -> float:
    """Round to pence half up, as the paper does (0.475 is printed 0.48)."""
    return float(Decimal(str(round(x, 9))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def stats(s: pd.Series) -> tuple[float, float, float, float]:
    return (r2(s.mean()), r2(s.std()), r2(s.min()), r2(s.max()))


def badge(key: tuple[str, str]) -> str:
    """The authors' white "<N> pack" badge on every multipack picture (read by eye on all 98:
    present on every pack, absent on every single bottle, N always the pack quantity)."""
    m = re.match(r"(\d+)x", LABELS[key][1])
    return f"{m.group(1)} pack" if m else ""


def label_text(key: tuple[str, str]) -> str:
    words = " / ".join(LABELS[key])
    return f"{badge(key)} / {words}" if badge(key) else words


def parse(key: tuple[str, str]) -> dict[str, Any]:
    name, size, price, ppl = LABELS[key]
    m = re.fullmatch(r"(?:(\d+)x)?([\d.]+)(ml/pint|ml|cl|l) ([\d.]+)%", size)
    assert m, (key, size)
    v, unit = float(m.group(2)), m.group(3)
    litres = v / 1000 if unit.startswith("ml") else v / 100 if unit == "cl" else v
    return {
        "name": PRINTED_NAME.get(name, name),
        "qty": int(m.group(1) or 1),
        "litres": round(litres, 4),
        "abv": float(m.group(4)),
        "price": float(price[1:]),
        "ppl": float(ppl[1:-4]),
    }


def _key(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def data(drink: str) -> pd.DataFrame:
    f = UNZ / "Data files" / f"Proportional pricing {DRINKS[drink]}_for_repository.csv"
    d = pd.read_csv(f, encoding="latin-1", low_memory=False)
    if drink == "Multipack":
        # Same content, other names: study 2's persona columns are lower case, its sizes are
        # in ml, and its picture codes read Trial<t>_<p>#<k>_1_1.
        d = d.rename(
            columns={
                "gender": "Gender",
                "age": "Age",
                "income": "Income",
                "Lager_freq": "Drink_freq",
            }
        )
        d["Size"] = d["Product_size"] / 1000
        d["Picture"] = d["Picture"].str.replace("#", "_", regex=False)
        d["Brand"] = sheet_brands(d)
    else:
        d["Pack_quantity"] = 1
    return d


# The deposit's Brand column is wrong for study 2's trials 29 and 30: it repeats trial 28's
# Budweiser / Stella Artois (29) and gives Carlsberg / Carlsberg Export (30), while their
# strengths, sizes, quantities and prices are those of the trial sheet's brands, Carlsberg /
# Carlsberg Export (29) and Stella Artois / Carlsberg Export (30), and match only those
# brands' pictures. So brands come from the trial sheet (Brand 1 is products 1-2 when its
# placement is Left, 3-4 when Right), asserted equal to the data's own Brand everywhere else.
BRAND_COLUMN_WRONG = {29, 30}
# Study 2 pictures in the folder that no page shows: an unused price for Budweiser's
# 10-pack, and the full-size Carling and Fosters 4-packs (both appear only beside an
# 18-pack, so only their smaller-drawn twins are used). Not catalogued.
NEVER_SHOWN = {"Multipack": {"Budweiser_440x10_PP.png", "Carling_440x4.png", "Fosters_440x4.png"}}


def sheet_brands(d: pd.DataFrame) -> pd.Series:
    sheet = pd.read_excel(UNZ / "Materials" / "Study 2 trials.xlsx", header=1)
    brand: dict[tuple[int, int], str] = {}
    for _, r in sheet.iterrows():
        b1 = str(r["Brand 1"]).replace("Kronenbourgh", "Kronenbourg")
        left, right = (b1, r["Brand 2"]) if r["Brand 1 placement"] == "Left" else (r["Brand 2"], b1)
        for k in (1, 2):
            brand[(int(r["Trial number"]), k)] = left
            brand[(int(r["Trial number"]), k + 2)] = right
    parts = d["Picture"].str.extract(r"Trial(\d+)_(?:SP|PP)_([1-4])_1_1").astype(int)
    out = pd.Series([brand[(t, k)] for t, k in zip(parts[0], parts[1], strict=True)], index=d.index)
    differs = set(parts[0][out != d["Brand"]])
    assert differs == BRAND_COLUMN_WRONG, sorted(differs)
    return out


def match(drink: str, d: pd.DataFrame) -> dict[str, str]:
    """Picture code -> file, by the label's printed name, size, strength, quantity and prices."""
    files = {k[1]: parse(k) for k in LABELS if k[0] == drink}
    prods = d.drop_duplicates("Picture").copy()
    parts = prods["Picture"].str.extract(r"Trial(\d+)_(SP|PP)_([1-4])_1_1")
    prods["page"] = parts[0] + parts[1]
    out: dict[str, str] = {}
    differs: set[tuple[str, str]] = set()
    for r in prods.itertuples():
        hits = []
        for f, p in files.items():
            same = (
                _key(p["name"]) == _key(r.Brand)
                and abs(p["litres"] - r.Size) < 1e-9
                and p["qty"] == r.Pack_quantity
                and abs(p["abv"] - r.ABV) < 1e-9
                and abs(p["ppl"] - r.Price_per_litre) <= 0.005 + 1e-9
            )
            if not same:
                continue
            if abs(p["price"] - r.Unit_price) <= 0.005 + 1e-9:
                hits.append(f)
            elif (drink, f) in PRICE_DIFFERS:
                hits.append(f)
                differs.add((drink, f))
        if len(hits) == 2:
            hits = [twin(drink, hits, r, prods)]
        assert len(hits) == 1, (drink, r.Picture, hits)
        out[r.Picture] = hits[0]
        container = "Can" if hits[0] in CANS else "Bottle"
        assert container == r.Container, (drink, r.Picture, hits[0], r.Container)
    assert differs == {k for k in PRICE_DIFFERS if k[0] == drink}, (drink, differs)
    unused = set(files) - set(out.values())
    assert unused == NEVER_SHOWN.get(drink, set()), (drink, sorted(unused))
    return out


def twin(drink: str, hits: list[str], r: Any, prods: pd.DataFrame) -> str:
    """Resolve a label-identical pair by the author's rule (AUTHOR_TWIN_RULE)."""
    assert drink == "Multipack", (drink, hits)
    small = [f for f in hits if "small" in f]
    normal = [f for f in hits if "small" not in f]
    assert len(small) == 1 and len(normal) == 1, hits
    assert LABELS[(drink, small[0])] == LABELS[(drink, normal[0])], hits
    other = prods[(prods["page"] == r.page) & (prods["Brand"] == r.Brand)]
    other = other[other["Picture"] != r.Picture]
    assert len(other) == 1, (r.Picture, len(other))
    q, q_other = int(r.Pack_quantity), int(other["Pack_quantity"].iloc[0])
    return small[0] if q < q_other and q_other > 1 else normal[0]


def twins_used(drink: str, d: pd.DataFrame) -> dict[str, tuple[int, ...]]:
    """Each twin file -> the trials (data numbering) whose pages show it."""
    out: dict[str, set[int]] = {}
    for code, f in match(drink, d).items():
        if f.replace("small", "") != f or (drink, f.replace(".png", "small.png")) in LABELS:
            out.setdefault(f, set()).add(int(code.split("_")[0][5:]))
    return {f: tuple(sorted(v)) for f, v in sorted(out.items())}


def screens(drink: str, d: pd.DataFrame) -> dict[tuple[int, str], list[str]]:
    """(trial, SP/PP) -> the four files, in the deposit's numbering 1-4."""
    files = match(drink, d)
    out: dict[tuple[int, str], list[str]] = {}
    for code, f in files.items():
        m = re.fullmatch(r"Trial(\d+)_(SP|PP)_([1-4])_1_1", code)
        assert m, code
        out.setdefault((int(m.group(1)), m.group(2)), [""] * 4)[int(m.group(3)) - 1] = f
    assert sorted(out) == [(t, p) for t in range(1, 31) for p in ("PP", "SP")], sorted(out)
    for t in range(1, 31):
        sp, pp = out[(t, "SP")], out[(t, "PP")]
        # Products 1-2 are one brand, 3-4 the other, and in each brand exactly one product's
        # price changes between the versions. In study 1 that is always the larger (1, 3).
        for a, b in ((0, 1), (2, 3)):
            changed = [
                parse((drink, sp[i]))["price"] != parse((drink, pp[i]))["price"] for i in (a, b)
            ]
            assert changed.count(True) == 1, (drink, t, a)
            if drink != "Multipack":
                assert changed == [True, False], (drink, t, a)
        names = [" ".join(LABELS[(drink, f)][:2]) for f in sp]
        assert len(set(names)) == 4, (drink, t, names)
    same = {
        (a, b)
        for a in range(1, 31)
        for b in range(a + 1, 31)
        if out[(a, "SP")] == out[(b, "SP")] or out[(a, "PP")] == out[(b, "PP")]
    }
    want = {REPEATED_TRIALS[drink]} if drink in REPEATED_TRIALS else set()
    assert same == want, (drink, same)
    for a, b in same:
        assert out[(a, "SP")] == out[(b, "SP")] and out[(a, "PP")] == out[(b, "PP")]
    return out


def shown_trial(drink: str, t: int) -> int:
    """The trial whose arm a page belongs to: a repeated trial is its first trial's arm."""
    a, b = REPEATED_TRIALS.get(drink, (0, 0))
    return a if t == b else t


def arm_codes(drink: str) -> dict[tuple[int, str], tuple[int, int]]:
    """(trial, SP/PP) -> (raw code, condition_num) for the arms built, in trial order."""
    out: dict[tuple[int, str], tuple[int, int]] = {}
    for t in range(1, 31):
        if shown_trial(drink, t) != t:
            continue
        for p in ("SP", "PP"):
            out[(t, p)] = (arm_num(t, p) + 1, len(out))
    return out


def image_id(drink: str, f: str) -> str:
    return f"{STUDY}_{drink.lower()}_{Path(f).stem}"


def arm_num(t: int, p: str) -> int:
    return (t - 1) * 2 + (0 if p == "SP" else 1)


def wide(drink: str, d: pd.DataFrame) -> pd.DataFrame:
    """One row per person: persona columns, a constant arm column per screen, the counts."""
    d = d.copy()
    parts = d["Picture"].str.extract(r"Trial(\d+)_(SP|PP)_([1-4])_1_1")
    d["col"] = "n_T" + parts[0] + "_" + parts[1] + "_" + parts[2]
    counts = d.pivot(index="ResponseId", columns="col", values="Number_bought")
    people = d.drop_duplicates("ResponseId").set_index("ResponseId")
    codes = arm_codes(drink)
    cols: dict[str, Any] = {}
    for t in range(1, 31):
        for p in ("SP", "PP"):
            cols[f"arm_T{t}_{p}"] = codes[(shown_trial(drink, t), p)][0]
            for k in range(1, 5):
                cols[f"n_T{t}_{p}_{k}"] = counts[f"n_T{t}_{p}_{k}"].astype(float)
    if drink in REPEATED_TRIALS:
        a, b = REPEATED_TRIALS[drink]
        for p in ("SP", "PP"):
            do = DO_PREFIX.get(drink, "DefaultQuestionBlock_DO_")
            pos_a = people[f"{do}Trial{a}_{p}"]
            pos_b = people[f"{do}Trial{b}_{p}"]
            assert (pos_a != pos_b).all()
            for k in range(1, 5):
                cols[f"n_T{a}_{p}_{k}"] = cols[f"n_T{a}_{p}_{k}"].where(pos_a < pos_b)
                cols[f"n_T{b}_{p}_{k}"] = cols[f"n_T{b}_{p}_{k}"].where(pos_b < pos_a)
    out = people[["Gender", "Age", "Income", "Drink_freq"]].copy()
    out = pd.concat([out, pd.DataFrame(cols, index=out.index)], axis=1).reset_index()
    assert len(out) == d["ResponseId"].nunique()
    assert int(out.isna().sum().sum()) == len(out) * 8 * (drink in REPEATED_TRIALS)
    return out


def wide_path(drink: str) -> Path:
    return RAW / f"{STUDY}_{DRINKS[drink]}_wide.csv"


def wide_csv(drink: str, d: pd.DataFrame) -> str:
    w = wide(drink, d)
    for c in w.columns:
        if c.startswith("n_") and (w[c].dropna() % 1 == 0).all():
            w[c] = w[c].astype("Int64")
    return w.to_csv(index=False)


def paper_check(drink: str, d: pd.DataFrame) -> list[str]:
    """Independent numbers from the paper, recomputed from the deposit and the pictures."""
    lines = []
    people = d.drop_duplicates("ResponseId")
    n, sexes, freqs = TABLE1[drink]
    got_sex = tuple(int((people["Gender"] == c).sum()) for c in (1, 2, 3))
    got_freq = tuple(int((people["Drink_freq"] == c).sum()) for c in (2, 3, 4, 5))
    assert (len(people), got_sex, got_freq) == (n, sexes, freqs), (drink, got_sex, got_freq)
    lines.append(f"Table 1: n={n}, gender {got_sex}, frequency {got_freq} - all equal")
    sc = screens(drink, d)
    if drink == "Multipack":
        return lines + _table2_multipack(d, sc)
    inc = []
    for t in range(1, 31):
        for k in (0, 2):
            inc.append(
                parse((drink, sc[(t, "PP")][k]))["price"]
                - parse((drink, sc[(t, "SP")][k]))["price"]
            )
    s = pd.Series(inc)
    mean, sd, lo, hi = TABLE2[drink]
    got = stats(s)
    lines.append(
        f"Table 2 price increase of the large product, from the printed labels: mean {got[0]}, "
        f"SD {got[1]}, range {got[2]}-{got[3]} (paper {mean}, {sd}, {lo}-{hi})"
    )
    assert got == (mean, sd, lo, hi), (drink, got)
    return lines


def _table2_multipack(d: pd.DataFrame, sc: dict[tuple[int, str], list[str]]) -> list[str]:
    types = d.drop_duplicates("Picture").assign(
        t=lambda x: x["Picture"].str.extract(r"Trial(\d+)_")[0].astype(int)
    )
    type_of = types.groupby("t")["Trial_type"].agg(lambda v: int(v.iloc[0])).to_dict()
    rows = []
    for t in range(1, 31):
        for a, b in ((0, 1), (2, 3)):
            inc = sum(
                parse(("Multipack", sc[(t, "PP")][i]))["price"]
                - parse(("Multipack", sc[(t, "SP")][i]))["price"]
                for i in (a, b)
            )
            rows.append((type_of[t], inc))
    lines = []
    for key, want in TABLE2_MULTIPACK.items():
        s = pd.Series([v for k, v in rows if key == "all" or k == key])
        got = stats(s)
        assert got == want, (key, got, want)
        lines.append(
            f"Table 2 price increase, trial type {key}, from the printed labels: mean {got[0]}, "
            f"SD {got[1]}, range {got[2]}-{got[3]} (paper {want[0]}, {want[1]}, "
            f"{want[2]}-{want[3]})"
        )
    return lines


def description(drink: str, f: str) -> str:
    container = "can" if f in CANS else "bottle"
    qty = parse((drink, f))["qty"]
    if qty > 1:
        text = (
            f"A photograph of a pack of {qty} {container}s of lager on a white background, with "
            f'a white square badge reading "{qty} pack" at its top right, above a price label in '
            "black type: the product's name in bold, its pack size and strength, its price in "
            "large bold type and its price per litre in small type. Every word of the badge and "
            "the label is quoted in text_in_image; the words printed on the packaging itself are "
            "not transcribed."
        )
        if "small" in f:
            text += (
                f" The same picture as the deposit's {f.replace('small', '')}, with the pack "
                "drawn smaller."
            )
        return text
    return (
        f"A photograph of a single {container} of {KIND[drink]} on a white background, above a "
        "price label in black type: the product's name in bold, its size and strength, its "
        "price in large bold type and its price per litre in small type. Every word of the "
        f"label is quoted in text_in_image; the words printed on the {container} itself are "
        "not transcribed."
    )


def catalogue_entries() -> dict[str, dict[str, str]]:
    from micromotives_datasets.images import sha256_of

    out: dict[str, dict[str, str]] = {}
    for drink, f in LABELS:
        if f in NEVER_SHOWN.get(drink, set()):
            continue
        rel = f"raw/{STUDY}/{PICS[drink]}/{f}"
        out[image_id(drink, f)] = {
            "file": rel,
            "sha256": sha256_of(REPO / "data" / rel),
            "source": (
                f"{ORDA}, shared by the author on 27 Nov 2026 "
                f"({PICS[drink].removeprefix('unz/')}/{f}); used unaltered"
            ),
            "licence": IMAGE_LICENCE,
            "text_in_image": label_text((drink, f)),
            "description": description(drink, f),
        }
    return out


def write_catalogue() -> None:
    """Add or refresh only this study's entries; re-read first, others are editing too."""
    path = REPO / "data" / "catalog" / "images.json"
    current = json.loads(path.read_text())
    current.update(catalogue_entries())
    path.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def notes(drink: str, d: pd.DataFrame, max_n: int, dropped: int) -> str:
    low = DRINKS[drink]
    checks = "\n".join(f"  {x}" for x in paper_check(drink, d))
    people = d["ResponseId"].nunique()
    n_arms = len(arm_codes(drink))
    repeated = ""
    if drink in REPEATED_TRIALS:
        a, b = REPEATED_TRIALS[drink]
        repeated = f"""

REPEATED PAGE. The trial sheet (Materials/Vodka trials.xlsx) gives trials {a} and {b} the same
four products at the same prices in both versions, so every person saw that page twice in
each version, at recorded positions. A row cannot say which answer came first (QC rule 24),
so each person keeps the showing they saw FIRST (by DefaultQuestionBlock_DO_Trial{a}/{b}_<p>)
and the later showing's four answers are blank in the derived file ({people * 8} answers
dropped). Trial {b} is the same arm as trial {a}, so {n_arms} arms are built, not 60."""
    return f"""Generated by scripts/gen_UKP1.py; edit the generator, not this file.

Kersbergen et al., "The effect of proportional pricing on alcohol purchasing in two online
experiments", Addiction (2024), doi:10.1111/add.16723, study 1, {low} version. UK adult
drinkers on Prolific; data shared by the author on 27 Nov 2026 ({ORDA}).

DESIGN. Within person. Each of {people} people saw 60 pages: 30 trials, each shown twice,
once at standard prices (SP, supermarket prices) and once at proportional prices (PP: the
larger product of each brand priced at the smaller product's price per litre). Each page
showed four products, a larger and a smaller size of two brands, each a picture carrying its
own price label, with a box under each for how many to buy. The page order was randomised
and IS recorded (DefaultQuestionBlock_DO_Trial<t>_<SP|PP>, 60 distinct positions per person;
positions 16, 32 and 48 are Q111-Q113, the breaks every 15 trials the paper describes). It
is not narrated, as in 4hjcf and k369t: 60 pages of four products each cannot be stated
before every page, and no page refers to another. The arms are the {n_arms} distinct pages (`trial` x
`pricing`); every person saw all of them, so each outcome names its page in a constant
column `arm_T<t>_<p>` of the derived file {STUDY}_{low}_wide.csv (`condition_var`).

WHICH PICTURE IS WHICH PRODUCT (proven, not guessed). The data give each page's products as
`Picture` codes Trial<t>_<SP|PP>_<k>_1_1 with brand, size, strength, unit price and price
per litre. Each code is matched to the ONE picture file whose printed label has that brand,
size, strength, price and price per litre (prices to the penny); every code finds exactly
one file and every file is used. Two declared exceptions: the label of Courlandes_75_SP.png
is printed "Curlandes" (matched as Courlandes), and the 18.7cl McGuigan and Trivento pictures
print £2.50 (at £12.03/ltr) where the data hold 0.187 x 12.03 = £2.25; each is the only
picture of its product, so they are matched without the price and the row quotes £2.50, as
shown. The data's Container agrees with what each picture shows (cans read by eye).
Independent check, from the paper:
{checks}{repeated}

CONDITION TEXT. shared_context is the pre-registration's vignette, which the pre-registration
says was "repeated at the top of the page" on every trial, fill [lager/wine/vodka] resolved
to "{low}". The survey is lost, so the pre-registration (the author: it "holds all the exact
question wordings") is the authority. Each arm then lists its four pictures, each with its
label quoted word-for-word as text_in_image ("name / size strength / price / price per
litre") and an <image> marker. The lead sentence is OURS: the pictures are listed in the
deposit's numbering 1-4 (larger A, smaller A, larger B, smaller B), and how they were
arranged on the page is not recorded (the paper's Figure 1 shows one example), so the row
says so rather than claiming a layout. Pictures are used unaltered. Words printed on the
bottles and cans themselves are not transcribed (see the catalogue descriptions).

OUTCOMES. One per product per page (240): 'How many of "<name> <size strength>" would you
buy to consume that evening?' The textbox's own wording is not in the pre-registration,
which says only that under each drink "is a textbox in which participants can enter how
many drinks they would purchase for that occasion", so the question is OURS, built from
the vignette's own words ("we will ask you how many you would buy to consume that
evening"). The answer is the number typed, 0-{max_n} (open box; the scale's top is the
largest answer given). {dropped} non-whole answer(s) (0.4) dropped. Zeros are answers:
the vignette asks for 0. The paper analyses UK units per page with zero-unit pages and
per-person outliers removed; the rows keep every answer as typed.

NOT BUILT. The adapted alcohol purchase task (its answers are not in the deposit; the paper
does not report it), the comprehension and attention checks, AUDIT, the readiness ruler and
the free-text questions. Display_order_APT_shopping_task (which task came first) is not
narrated: the other task asked about different, hypothetical next-week purchases.

PERSONA. From the deposit's columns only. Gender (codebook: 1 Male, 2 Female, 3 "Other,
please specify", rendered "Other" as the paper's Table 1 does; 4 "Prefer not to say" does
not occur). Age is held only as a band ("18-25" ... "66-75"), so it is `age_band`, never an
age. Household income: the codebook's 17 bands, word-for-word (scheme uk_ukp1_prolific in
the income crosswalk). How often the person drinks {low} (asked after the task): codes 2-5,
labelled as in the paper's Table 1 (the codebook omits "2 to 3 times a week"; for vodka it
also calls the item "red wine consumption", a slip). The deposit already excludes the three
people the paper excluded for not drinking their drink type (n = 70 / 68 / 69 = Table 1).

UK CHECK. UK drinkers on Prolific, UK supermarket products and prices in pounds (Tesco,
Sainsbury's, Asda, per the paper). UK by construction.

JEV (recipe_prep, 27 Nov 2026). Not run: recipe_prep.py reads .sav/.dta only, and this
deposit is CSV with its labels in an Excel codebook. Nothing in it needed a judgement of
meaning beyond the four persona columns, whose labels the codebook gives.

ANSWER KEY. None in SocSci210. Checked against the paper's Tables 1 and 2 (above); Table 3's
mixed models cannot be reproduced without its outlier rule, so they are not used.

STUDY 2. The lager multipack experiment is built separately, as UKP1_multipack.yaml."""


def twin_lines(d: pd.DataFrame) -> list[str]:
    """Which twin each page used, checked against the data's own trial type."""
    types = d.drop_duplicates("Picture").assign(
        t=lambda x: x["Picture"].str.extract(r"Trial(\d+)_")[0].astype(int)
    )
    type_of = types.groupby("t")["Trial_type"].agg(lambda v: int(v.iloc[0])).to_dict()
    lines = []
    for f, trials in twins_used("Multipack", d).items():
        kinds = {type_of[t] for t in trials}
        # Her rule, read against the deposit's coding: normal files only on equal-quantity
        # pages (type 1), smaller-drawn files only beside a larger multipack (types 2, 3).
        assert kinds <= ({2, 3} if "small" in f else {1}), (f, trials, kinds)
        lines.append(f"  {f}: trials {', '.join(map(str, trials))} (type {sorted(kinds)})")
    return lines


def notes_multipack(d: pd.DataFrame, max_n: int) -> str:
    drink = "Multipack"
    checks = "\n".join(f"  {x}" for x in paper_check(drink, d))
    twins = "\n".join(twin_lines(d))
    people = d["ResponseId"].nunique()
    n_arms = len(arm_codes(drink))
    return f"""Generated by scripts/gen_UKP1.py; edit the generator, not this file.

Kersbergen et al., "The effect of proportional pricing on alcohol purchasing in two online
experiments", Addiction (2024), doi:10.1111/add.16723, study 2: lager multipacks. UK adult
lager drinkers on Prolific; data shared by the author on 27 Nov 2026 ({ORDA}).

DESIGN. Within person. Each of {people} people saw 60 pages: 30 trials, each shown twice,
at standard prices (SP) and at proportional prices (PP: within each brand, the product with
the lower price per litre repriced at the other's price per litre). Each page showed two
options of each of two brands, each a picture carrying its own price label, with a box under
each for how many to buy. Trial types (the data's Trial_type, equal to the trial sheet's):
1 = size difference only (4x568ml vs 4x440ml cans, trials 1-10), 2 = quantity difference only
(a 4-pack vs a 10-, 12-, 15- or 18-pack, trials 11-20), 3 = size and quantity difference (a
single large bottle vs a 4- or 12-pack, trials 21-25; a 10- or 15-pack of 440ml vs a 4-pack of
568ml, trials 26-30). The page order was randomised and IS recorded
(Shopping_task_DO_Trial<t>_<SP|PP>, 60 distinct positions per person; 16, 32 and 48 are
Q111-Q113, the breaks). It is not narrated, as in study 1. The arms are the {n_arms} pages
(`trial` x `pricing`); each outcome names its page in a constant column `arm_T<t>_<p>` of
{STUDY}_multipack_wide.csv (`condition_var`).

WHICH PICTURE IS WHICH PRODUCT. Each product code (Trial<t>_<SP|PP>#<k>_1_1) is matched to the
picture whose printed label has its brand, unit size, pack quantity, strength, price and
price per litre (prices to the penny). Every code finds one label. Two corrections:
* BRANDS. The deposit's Brand column is wrong for trials 29 and 30 (it repeats trial 28's
  Budweiser / Stella Artois for 29, and says Carlsberg / Carlsberg Export for 30), while
  their strengths, sizes and prices are those of the trial sheet's brands (Carlsberg /
  Carlsberg Export; Stella Artois / Carlsberg Export) and match only those pictures. Brands
  are therefore read from Materials/Study 2 trials.xlsx (Brand 1 is products 1-2 when its
  placement is Left), asserted equal to the data's Brand in the other 28 trials.
* TWINS. Eleven pictures have a twin with the identical label, the pack drawn smaller
  (`*_440x4small`, `*_568x4_SPsmall`); the data cannot tell them apart. The mapping is the
  author's statement, not a file. Inge Kersbergen to rich, 27 Nov 2026, word for word:
  "{AUTHOR_TWIN_RULE}"
  Her clause numbers do not follow the deposit's coding (above: 1 is equal quantities, 2 a
  4-pack beside a larger pack), but her descriptions are unambiguous and are what is applied,
  from each page's own pack quantities: the smaller-drawn file when the product is the
  smaller quantity beside a larger multipack of the same brand, the normal file otherwise.
  Asserted: each normal file is used only on type-1 pages, each smaller one only on type-2
  or type-3 pages, and every twin resolves to exactly one file on every page:
{twins}
* NOT SHOWN. Three files in the folder appear on no page and are not catalogued:
  {", ".join(sorted(NEVER_SHOWN[drink]))}.
The data's Container agrees with what each picture shows. Independent check, from the paper:
{checks}

CONDITION TEXT. shared_context is the study 2 pre-registration's vignette (OSF vy4k9,
"Multipack proportional pricing pre-registration.pdf", fetched 27 Nov 2026, kept in
data/raw/UKP1/osf/), "repeated at the top of the page" on every trial; the survey itself is
lost. Each arm lists its four pictures with their words quoted word-for-word as text_in_image:
the authors' "<N> pack" badge on every multipack picture, then the label ("name / pack size
strength / price / price per litre"; size and strength sit on two lines and are joined), and
an <image> marker. The lead sentence is OURS, as in study 1. Pictures are used unaltered; the
words printed on the packaging itself are not transcribed.

OUTCOMES. One per product per page (240): 'How many of "<name> <pack size strength>" would
you buy to consume that evening?', OURS, built from the vignette's words as in study 1 (the
pre-registration gives no textbox wording). The answer is the number typed, 0-{max_n} (the
largest answer given); no non-whole answers. Zeros are answers. The paper analyses UK units
per page with zero-unit pages and outliers removed; the rows keep every answer.

NOT BUILT. The comprehension and attention checks, AUDIT, the readiness ruler and the
free-text questions (scenario_imagined, aims, other). Study 2 had no purchase task.

PERSONA. From the deposit's columns: gender (1 Male, 2 Female, 3 "Other, please specify",
rendered "Other"), age (bands only, so `age_band`), income (the codebook's 17 bands, scheme
uk_ukp1_prolific), Lager_freq (codes 2-5, labelled as in the paper's Table 1, whose counts
they equal). All 90 people are in the paper's analysis.

UK CHECK. UK lager drinkers on Prolific, UK supermarket products and prices in pounds.

JEV (recipe_prep, 27 Nov 2026). Not run: recipe_prep.py reads .sav/.dta only; this deposit is
CSV with an Excel codebook.

ANSWER KEY. None in SocSci210. Checked against the paper's Tables 1 and 2 (above)."""


def recipe(drink: str) -> tuple[dict[str, Any], str]:
    d = data(drink)
    sc = screens(drink, d)
    low = DRINKS[drink]
    nb = d["Number_bought"]
    whole = nb[nb % 1 == 0]
    max_n = int(whole.max())
    dropped = int((nb % 1 != 0).sum())
    arms = []
    for (t, p), (raw, num) in arm_codes(drink).items():
        files = sc[(t, p)]
        body = " ".join(f'"{label_text((drink, f))}" <image>' for f in files)
        arms.append(
            {
                "raw": raw,
                "condition_num": num,
                "factors": {"trial": f"{t:02d}", "pricing": PRICING[p]},
                "text": f"{LEAD} {body}",
                "images": [image_id(drink, f) for f in files],
            }
        )
    outcomes = []
    for t in range(1, 31):
        for p in ("SP", "PP"):
            for k, f in enumerate(sc[(t, p)], start=1):
                name, size, _, _ = LABELS[(drink, f)]
                outcomes.append(
                    {
                        "var": f"n_T{t}_{p}_{k}",
                        "task_num": (t - 1) * 8 + (0 if p == "SP" else 4) + (k - 1),
                        "question": (
                            f'How many of "{name} {size}" would you buy to consume that evening?'
                        ),
                        "scale": {"min": 0, "max": max_n},
                        "condition_var": f"arm_T{t}_{p}",
                    }
                )
    r: dict[str, Any] = {
        "study_id": STUDY,
        "experiment": low,
        "source": "orda",
        "title": (
            "Proportional pricing of alcohol, lager multipacks: 60 shop pages of four real UK "
            "packs at standard or proportional prices; how many of each to buy (UK, Prolific)"
            if drink == "Multipack"
            else f"Proportional pricing of alcohol, single {low} products: 60 shop pages of "
            "four real UK products at standard or proportional prices; how many of each to "
            "buy (UK, Prolific)"
        ),
        "data_file": wide_path(drink).name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "notes": notes_multipack(d, max_n)
        if drink == "Multipack"
        else notes(drink, d, max_n, dropped),
        "participant_id_var": "ResponseId",
        "condition": {
            "source_var": "arm_T1_SP",
            "shared_context": VIGNETTE.format(drink=low),
            "factors": ["trial", "pricing"],
            "considered_and_rejected": (
                {"Shopping_task_DO_*": "Each page's recorded position (1-63); not narrated."}
                if drink == "Multipack"
                else {
                    "DefaultQuestionBlock_DO_*": "Each page's recorded position (1-63); "
                    "not narrated.",
                    "Display_order_APT_shopping_task": "Which task came first; the other "
                    "task is not built.",
                }
            ),
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {i: i for i in range(max_n + 1)},
        "persona_map": {
            "gender": "Gender",
            "age_band": "Age",
            "income": "Income",
            f"how_often_drinks_{KIND[drink]}": "Drink_freq",
        },
        "persona_label_rewrite": {"Gender": GENDER, "Income": INCOME, "Drink_freq": FREQ},
    }
    return r, wide_csv(drink, d)


def recipe_path(drink: str) -> Path:
    return REPO / "recipes" / "images" / f"{STUDY}_{DRINKS[drink]}.yaml"


def render(drink: str) -> tuple[str, str]:
    r, csv = recipe(drink)
    return yaml.safe_dump(r, sort_keys=False, allow_unicode=True, width=100), csv


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--catalogue", action="store_true", help="add this study's images.json entries")
    args = ap.parse_args()
    if args.catalogue:
        write_catalogue()
        print(f"updated data/catalog/images.json ({STUDY} entries only)")
        return 0
    bad = 0
    for drink in DRINKS:
        text, csv = render(drink)
        rp, wp = recipe_path(drink), wide_path(drink)
        if args.check:
            for path, want in ((rp, text), (wp, csv)):
                same = path.exists() and path.read_text() == want
                print(f"{path.name}: {'matches' if same else 'DIFFERS from'} generator")
                bad += not same
            continue
        rp.write_text(text)
        wp.write_text(csv)
        print(f"wrote {rp.relative_to(REPO)} and {wp.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
