"""API Utils."""
import numpy as np
import json
import pandas as pd
import boto3
from smart_open import open  # relies on $AWS_ACCESS_KEY_ID and $AWS_SECRET_ACCESS_KEY
from os.path import join
import os

if os.environ.get("AWS_REGION"):  # if running on AWS Lambda
    AWS_ACCESS_KEY_ID = os.environ["ACCESS_KEY"]
    AWS_SECRET_ACCESS_KEY = os.environ["SECRET_ACCESS"]
else:  # if running locally
    AWS_ACCESS_KEY_ID = os.environ["AWS_ACCESS_KEY_ID"]
    AWS_SECRET_ACCESS_KEY = os.environ["AWS_SECRET_ACCESS_KEY"]

S3_BUCKET = "aml-risk-data"  # the s3 bucket where the cached dataframes are stored in
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")
MODEL_LAMBDA_FUNCTION_NAME = "aml-model-amlmodel-K5MC8O8A7HQH"

CLIENT = boto3.client(
    "lambda",
    region_name=AWS_REGION,
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
)

MOCK_RESPONSE = os.environ.get("MOCK_RESPONSE", True)
DATA_DIR = f"s3://{S3_BUCKET}/static/data"
MOCK_DIR = join(DATA_DIR, "mock_response")
PROPOSAL_CACHE_DIR = join(DATA_DIR, "proposal")
ELN_CACHE_DIR = join(DATA_DIR, "eln")
COMP_CACHE_DIR = join(DATA_DIR, "comp")

SKIP = pd.read_csv(open(join(DATA_DIR, "skiprows.csv")))["skip"].tolist()

PSTATE_MAP = {
    "pstate1": "Alive",
    "pstate2": "Alive in CR",
    "pstate3": "Alive in Relapse",
    "pstate4": "Death in CR",
    "pstate5": "Death in Relapse",
    "pstate6": "Death without CR",
}

MUTATION_LIST = [
    {"type": "Genetic", "name": "ASXL1"},
    {"type": "Genetic", "name": "ASXL2"},
    {"type": "Genetic", "name": "ASXL3"},
    {"type": "Genetic", "name": "ATRX"},
    {"type": "Genetic", "name": "BAGE3"},
    {"type": "Genetic", "name": "BCOR"},
    {"type": "Genetic", "name": "BRAF"},
    {"type": "Genetic", "name": "CBFB"},
    {"type": "Genetic", "name": "CBL"},
    {"type": "Genetic", "name": "CDKN2A"},
    {"type": "Genetic", "name": "CEBPA_bi"},
    {"type": "Genetic", "name": "CEBPA_mono"},
    {"type": "Genetic", "name": "CNTN5"},
    {"type": "Genetic", "name": "CREBBP"},
    {"type": "Genetic", "name": "CSF1R"},
    {"type": "Genetic", "name": "CSF3R"},
    {"type": "Genetic", "name": "CTCF"},
    {"type": "Genetic", "name": "CUL2"},
    {"type": "Genetic", "name": "CUX1"},
    {"type": "Genetic", "name": "DNMT3A"},
    {"type": "Genetic", "name": "EED"},
    {"type": "Genetic", "name": "ETV6"},
    {"type": "Genetic", "name": "EZH2"},
    {"type": "Genetic", "name": "FBXW7"},
    {"type": "Genetic", "name": "ITD"},
    {"type": "Genetic", "name": "FLT3_TKD"},
    {"type": "Genetic", "name": "FLT3_other"},
    {"type": "Genetic", "name": "GATA1"},
    {"type": "Genetic", "name": "GATA2"},
    {"type": "Genetic", "name": "GNAS"},
    {"type": "Genetic", "name": "GNB1"},
    {"type": "Genetic", "name": "IDH1"},
    {"type": "Genetic", "name": "IDH2_p.R140"},
    {"type": "Genetic", "name": "IDH2_p.R172"},
    {"type": "Genetic", "name": "JAK2"},
    {"type": "Genetic", "name": "JAK3"},
    {"type": "Genetic", "name": "KANSL1"},
    {"type": "Genetic", "name": "KDM6A"},
    {"type": "Genetic", "name": "KIT"},
    {"type": "Genetic", "name": "KMT2C"},
    {"type": "Genetic", "name": "KMT2D"},
    {"type": "Genetic", "name": "KMT2E"},
    {"type": "Genetic", "name": "KRAS"},
    {"type": "Genetic", "name": "LUC7L2"},
    {"type": "Genetic", "name": "MED12"},
    {"type": "Genetic", "name": "MLL"},
    {"type": "Genetic", "name": "MPL"},
    {"type": "Genetic", "name": "MYC"},
    {"type": "Genetic", "name": "NF1"},
    {"type": "Genetic", "name": "NFE2"},
    {"type": "Genetic", "name": "NOTCH1"},
    {"type": "Genetic", "name": "NPM1"},
    {"type": "Genetic", "name": "NRAS_other"},
    {"type": "Genetic", "name": "NRAS_p.G12_13"},
    {"type": "Genetic", "name": "NRAS_p.Q61_62"},
    {"type": "Genetic", "name": "PDS5B"},
    {"type": "Genetic", "name": "PHF6"},
    {"type": "Genetic", "name": "PPFIA2"},
    {"type": "Genetic", "name": "PRPF8"},
    {"type": "Genetic", "name": "PTEN"},
    {"type": "Genetic", "name": "PTPN11"},
    {"type": "Genetic", "name": "PTPRF"},
    {"type": "Genetic", "name": "PTPRT"},
    {"type": "Genetic", "name": "RAD21"},
    {"type": "Genetic", "name": "RIT1"},
    {"type": "Genetic", "name": "RUNX1"},
    {"type": "Genetic", "name": "S100B"},
    {"type": "Genetic", "name": "SETBP1"},
    {"type": "Genetic", "name": "SF1"},
    {"type": "Genetic", "name": "SF3B1"},
    {"type": "Genetic", "name": "SMC1A"},
    {"type": "Genetic", "name": "SMC3"},
    {"type": "Genetic", "name": "SMG1"},
    {"type": "Genetic", "name": "SPP1"},
    {"type": "Genetic", "name": "SRSF2"},
    {"type": "Genetic", "name": "STAG2"},
    {"type": "Genetic", "name": "STAT5B"},
    {"type": "Genetic", "name": "SUZ12"},
    {"type": "Genetic", "name": "TET2"},
    {"type": "Genetic", "name": "TP53"},
    {"type": "Genetic", "name": "U2AF1_p.S34"},
    {"type": "Genetic", "name": "U2AF1_p.Q157"},
    {"type": "Genetic", "name": "WT1"},
    {"type": "Genetic", "name": "ZRSR2"},
    {"type": "CNA", "name": "add_1", "label": "add(1)"},
    {"type": "CNA", "name": "add_2", "label": "add(2)"},
    {"type": "CNA", "name": "add_3", "label": "add(3)"},
    {"type": "CNA", "name": "add_4", "label": "add(4)"},
    {"type": "CNA", "name": "add_5", "label": "add(5)"},
    {"type": "CNA", "name": "add_6", "label": "add(6)"},
    {"type": "CNA", "name": "add_7", "label": "add(7)"},
    {"type": "CNA", "name": "add_8", "label": "add(8)"},
    {"type": "CNA", "name": "add_9", "label": "add(9)"},
    {"type": "CNA", "name": "add_10", "label": "add(10)"},
    {"type": "CNA", "name": "add_11", "label": "add(11)"},
    {"type": "CNA", "name": "add_12", "label": "add(12)"},
    {"type": "CNA", "name": "add_13", "label": "add(13)"},
    {"type": "CNA", "name": "add_14", "label": "add(14)"},
    {"type": "CNA", "name": "add_15", "label": "add(15)"},
    {"type": "CNA", "name": "add_16", "label": "add(16)"},
    {"type": "CNA", "name": "add_17", "label": "add(17)"},
    {"type": "CNA", "name": "add_18", "label": "add(18)"},
    {"type": "CNA", "name": "add_19", "label": "add(19)"},
    {"type": "CNA", "name": "add_20", "label": "add(20)"},
    {"type": "CNA", "name": "add_21", "label": "add(21)"},
    {"type": "CNA", "name": "add_22", "label": "add(22)"},
    {"type": "CNA", "name": "del_1", "label": "del(1)"},
    {"type": "CNA", "name": "del_2", "label": "del(2)"},
    {"type": "CNA", "name": "del_3", "label": "del(3)"},
    {"type": "CNA", "name": "del_4", "label": "del(4)"},
    {"type": "CNA", "name": "del_5", "label": "del(5)"},
    {"type": "CNA", "name": "del_6", "label": "del(6)"},
    {"type": "CNA", "name": "del_7", "label": "del(7)"},
    {"type": "CNA", "name": "del_8", "label": "del(8)"},
    {"type": "CNA", "name": "del_9", "label": "del(9)"},
    {"type": "CNA", "name": "del_10", "label": "del(10)"},
    {"type": "CNA", "name": "del_11", "label": "del(11)"},
    {"type": "CNA", "name": "del_12", "label": "del(12)"},
    {"type": "CNA", "name": "del_13", "label": "del(13)"},
    {"type": "CNA", "name": "del_14", "label": "del(14)"},
    {"type": "CNA", "name": "del_15", "label": "del(15)"},
    {"type": "CNA", "name": "del_16", "label": "del(16)"},
    {"type": "CNA", "name": "del_17", "label": "del(17)"},
    {"type": "CNA", "name": "del_18", "label": "del(18)"},
    {"type": "CNA", "name": "del_19", "label": "del(19)"},
    {"type": "CNA", "name": "del_20", "label": "del(20)"},
    {"type": "CNA", "name": "del_21", "label": "del(21)"},
    {"type": "CNA", "name": "del_22", "label": "del(22)"},
    {"type": "CNA", "name": "minusy", "label": "Minus chrY"},
    {"type": "CNA", "name": "complex", "label": "Complex: 3 or more aneuploidies."},
    {"type": "Fusions", "name": "t_v_11", "label": "t(v;11)"},
    {"type": "Fusions", "name": "t_10_21", "label": "t(10;21)"},
    {"type": "Fusions", "name": "t_12_13", "label": "t(12;13)"},
    {"type": "Fusions", "name": "t_12_17", "label": "t(12;17)"},
    {"type": "Fusions", "name": "t_12_22", "label": "t(12;22)"},
    {"type": "Fusions", "name": "t_13_19", "label": "t(13;19)"},
    {"type": "Fusions", "name": "t_15_16", "label": "t(15;16)"},
    {"type": "Fusions", "name": "t_15_17", "label": "t(15;17)"},
    {"type": "Fusions", "name": "t_16_17", "label": "t(16;17)"},
    {"type": "Fusions", "name": "t_16_21", "label": "t(16;21)"},
    {"type": "Fusions", "name": "t_17_19", "label": "t(17;19)"},
    {"type": "Fusions", "name": "t_17_21", "label": "t(17;21)"},
    {"type": "Fusions", "name": "t_1_12", "label": "t(1;12)"},
    {"type": "Fusions", "name": "t_1_14", "label": "t(1;14)"},
    {"type": "Fusions", "name": "t_1_16", "label": "t(1;16)"},
    {"type": "Fusions", "name": "t_1_17", "label": "t(1;17)"},
    {"type": "Fusions", "name": "t_1_19", "label": "t(1;19)"},
    {"type": "Fusions", "name": "t_1_3", "label": "t(1;3)"},
    {"type": "Fusions", "name": "t_1_4", "label": "t(1;4)"},
    {"type": "Fusions", "name": "t_1_5", "label": "t(1;5)"},
    {"type": "Fusions", "name": "t_1_6", "label": "t(1;6)"},
    {"type": "Fusions", "name": "t_2_17", "label": "t(2;17)"},
    {"type": "Fusions", "name": "t_2_3", "label": "t(2;3)"},
    {"type": "Fusions", "name": "t_2_5", "label": "t(2;5)"},
    {"type": "Fusions", "name": "t_2_7", "label": "t(2;7)"},
    {"type": "Fusions", "name": "t_2_9", "label": "t(2;9)"},
    {"type": "Fusions", "name": "t_3_16", "label": "t(3;16)"},
    {"type": "Fusions", "name": "t_3_21", "label": "t(3;21)"},
    {"type": "Fusions", "name": "t_3_5", "label": "t(3;5)"},
    {"type": "Fusions", "name": "t_3_7", "label": "t(3;7)"},
    {"type": "Fusions", "name": "t_3_9", "label": "t(3;9)"},
    {"type": "Fusions", "name": "t_4_12", "label": "t(4;12)"},
    {"type": "Fusions", "name": "t_4_21", "label": "t(4;21)"},
    {"type": "Fusions", "name": "t_4_9", "label": "t(4;9)"},
    {"type": "Fusions", "name": "t_5_12", "label": "t(5;12)"},
    {"type": "Fusions", "name": "t_5_17", "label": "t(5;17)"},
    {"type": "Fusions", "name": "t_5_9", "label": "t(5;9)"},
    {"type": "Fusions", "name": "t_6_9", "label": "t(6;9)"},
    {"type": "Fusions", "name": "t_7_16", "label": "t(7;16)"},
    {"type": "Fusions", "name": "t_7_17", "label": "t(7;17)"},
    {"type": "Fusions", "name": "t_7_8", "label": "t(7;8)"},
    {"type": "Fusions", "name": "t_8_10", "label": "t(8;10)"},
    {"type": "Fusions", "name": "t_8_13", "label": "t(8;13)"},
    {"type": "Fusions", "name": "t_8_16", "label": "t(8;16)"},
    {"type": "Fusions", "name": "t_8_17", "label": "t(8;17)"},
    {"type": "Fusions", "name": "t_8_21", "label": "t(8;21)"},
    {"type": "Fusions", "name": "t_9_11", "label": "t(9;11)"},
    {"type": "Fusions", "name": "t_9_13", "label": "t(9;13)"},
    {"type": "Fusions", "name": "t_9_17", "label": "t(9;17)"},
    {"type": "Fusions", "name": "t_9_22", "label": "t(9;22)"},
    {"type": "Fusions", "name": "others_transloc", "label": "Others Translocations"},
    {"type": "Fusions", "name": "inv_3", "label": "inv(3)"},
    {"type": "Fusions", "name": "inv_16", "label": "inv(16)"},
]


# Rename States for all dataframes
def rename_states(df):
    """Add proper column names to dataframes."""
    PSTATE_MAP = {
        "pstate1": "Alive",
        "pstate2": "Alive in CR",
        "pstate3": "Alive in Relapse",
        "pstate4": "Death in CR",
        "pstate5": "Death in Relapse",
        "pstate6": "Death without CR",
    }
    return json.loads(df.rename(PSTATE_MAP, axis="columns").to_json(orient="records"))


def eln_2017_classification(df_merge):
    """
    Build the ELN 2017 classification of AML for the dataframe given in input.

    The classification is a new column labeled 'eln_2017'

    It supposes that the following are columns of the input:
        t_8_21, inv_16, t_16_16, CEBPA_bi, NPM1, FLT3_ITD t_9_11, TP53,
        t_6_9, MLL, t_9_22, inv_3, t_3_3, minus5, del_5q, minus7, minus17,
        RUNX1 (or hotspots starting with RUNX1), ASXL1 (ibid), complex

        :param df_final:
        :return: pandas.DataFrame, copy of df_final with 'eln_2017' column
    """
    df = df_merge.copy(deep=True)
    df.loc[:, "eln_2017"] = np.nan
    df.loc[(df.eln_2017.isnull()) & (df.inv_16 == 1), "eln_2017"] = "favorable"
    df.loc[(df.eln_2017.isnull()) & (df.t_15_17 == 1), "eln_2017"] = "favorable"
    df.loc[(df.eln_2017.isnull()) & (df.t_9_11 == 1), "eln_2017"] = "intermediate"
    df.loc[(df.eln_2017.isnull()) & (df.complex == 1), "eln_2017"] = "adverse"
    df.loc[(df.eln_2017.isnull()) & (df.TP53 == 1), "eln_2017"] = "adverse"
    df.loc[(df.eln_2017.isnull()) & (df.t_6_9 == 1), "eln_2017"] = "adverse"
    if "MLL_PTD" in df.columns.values:
        df.loc[(df.eln_2017.isnull()) & (df.MLL_PTD == 1), "eln_2017"] = "adverse"
    else:
        df.loc[(df.eln_2017.isnull()) & (df.MLL == 1), "eln_2017"] = "adverse"
    df.loc[(df.eln_2017.isnull()) & (df.t_9_22 == 1), "eln_2017"] = "adverse"
    df.loc[(df.eln_2017.isnull()) & (df.inv_3 == 1), "eln_2017"] = "adverse"
    df.loc[
        (df.eln_2017.isnull())
        & ((df.minus5 == 1) | (df.del_5q == 1) | (df.minus7 == 1) | (df.minus17 == 1)),
        "eln_2017",
    ] = "adverse"
    df.loc[
        (df.eln_2017.isnull()) & (df.NPM1 == 0) & (df.ITD == 1), "eln_2017"
    ] = "adverse"  # yanis change for my dataset FLT3_ITD to new ITD

    df.loc[(df.eln_2017.isnull()) & (df.t_8_21 == 1), "eln_2017"] = "favorable"

    df.loc[(df.eln_2017.isnull()) & (df.CEBPA_bi == 1), "eln_2017"] = "favorable"
    df.loc[
        (df.eln_2017.isnull()) & (df.NPM1 == 1) & (df.ITD == 0), "eln_2017"
    ] = "favorable"  # yanis change for my dataset FLT3_ITD to new ITD

    # As we distinguish between hotspot mutations,  several columns may encode
    # for a gene mutation

    for col in [c for c in df.columns if c.startswith("RUNX1")]:
        df.loc[(df.eln_2017.isnull()) & (df[col] == 1), "eln_2017"] = "adverse"
    for col in [c for c in df.columns if c.startswith("ASXL1")]:
        df.loc[(df.eln_2017.isnull()) & (df[col] == 1), "eln_2017"] = "adverse"

    for col in [
        x for x in df.columns if (x.startswith("minus") or x.startswith("del"))
    ]:
        df.loc[(df.eln_2017.isnull()) & (df[col] == 1), "eln_2017"] = "adverse"

    df.loc[
        (df.eln_2017.isnull()) & (df.NPM1 == 0) & (df.ITD == 0), "eln_2017"
    ] = "intermediate"  # yanis change for my dataset FLT3_ITD to new ITD
    df.loc[
        (df.eln_2017.isnull()) & (df.NPM1 == 1) & (df.ITD == 1), "eln_2017"
    ] = "intermediate"
    df.loc[
        (df.eln_2017.isnull()) & (df.t_v_11 == 1), "eln_2017"
    ] = "adverse"  # latest change
    df.loc[df.eln_2017.isnull(), "eln_2017"] = "intermediate"

    return df.eln_2017
