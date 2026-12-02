
import polars as pl


DEMO_SCHEMA = {
    "primaryid": pl.Int64,
    "caseid": pl.Int64,
    "caseversion": pl.Int32,
    "i_f_code": pl.String,
    "event_dt": pl.String,
    "mfr_dt": pl.String,
    "init_fda_dt": pl.String,
    "fda_dt": pl.String,
    "rept_cod": pl.String,
    "auth_num": pl.String,
    "mfr_num": pl.String,
    "mfr_sndr": pl.String,
    "lit_ref": pl.String,
    "age": pl.Float64,
    "age_cod": pl.String,
    "age_grp": pl.String,
    "sex": pl.String,
    "e_sub": pl.String,
    "wt": pl.Float64,
    "wt_cod": pl.String,
    "rept_dt": pl.String,
    "to_mfr": pl.String,
    "occp_cod": pl.String,
    "reporter_country": pl.String,
    "occr_country": pl.String,
}


DRUG_SCHEMA = {
    "primaryid": pl.Int64,
    "caseid": pl.Int64,
    "drug_seq": pl.Int32,
    "role_cod": pl.String,
    "drugname": pl.String,
    "prod_ai": pl.String,
    "val_vbm": pl.Int32,
    "route": pl.String,
    "dose_vbm": pl.String,
    "cum_dose_chr": pl.String,
    "cum_dose_unit": pl.String,
    "dechal": pl.String,
    "rechal": pl.String,
    "lot_num": pl.String,
    "exp_dt": pl.String,
    "nda_num": pl.String,
    "dose_amt": pl.String,
    "dose_unit": pl.String,
    "dose_form": pl.String,
    "dose_freq": pl.String,
}


INDI_SCHEMA = {
    "primaryid": pl.Int64,
    "caseid": pl.Int64,
    "indi_drug_seq": pl.Int32,
    "indi_pt": pl.String,
}


OUTC_SCHEMA = {
    "primaryid": pl.Int64,
    "caseid": pl.Int64,
    "outc_cod": pl.String,
}


REAC_SCHEMA = {
    "primaryid": pl.Int64,
    "caseid": pl.Int64,
    "pt": pl.String,
    "drug_rec_act": pl.String,
}


RPSR_SCHEMA = {
    "primaryid": pl.Int64,
    "caseid": pl.Int64,
    "rpsr_cod": pl.String,
}


THER_SCHEMA = {
    "primaryid": pl.Int64,
    "caseid": pl.Int64,
    "dsg_drug_seq": pl.Int32,
    "start_dt": pl.String,
    "end_dt": pl.String,
    "dur": pl.Float64,
    "dur_cod": pl.String,
}


TABLE_SCHEMAS = {
    "demographics": DEMO_SCHEMA,
    "drug": DRUG_SCHEMA,
    "indications": INDI_SCHEMA,
    "outcomes": OUTC_SCHEMA,
    "reactions": REAC_SCHEMA,
    "reporters": RPSR_SCHEMA,
    "therapy": THER_SCHEMA,
}
