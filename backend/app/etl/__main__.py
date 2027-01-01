"""
Load published data into the database.

    python -m app.etl load enrollment --year 2026            # load one year
    python -m app.etl load enrollment --year 2026 --dry-run  # show what would change, write nothing
    python -m app.etl fetch naep                             # download a dataset that comes from an online service

To add a new year: put the file in app/alembic/assets, raise year_end in the dataset's
config, then load that year. Rows are inserted, or updated when they already exist, so
loading the same year twice is safe. The API cache expires after CACHE_DEFAULT_TTL;
restart the web dynos to see new data immediately.
"""
import argparse
import logging
import sys

from app.core.db import engine
from app.etl import (
    acs,
    adequacy_aid,
    assessment,
    census_finance,
    child_care,
    class_size,
    cost_per_pupil,
    doe_form_cost_per_pupil,
    early_exit,
    education_freedom_account,
    education_freedom_account_provider,
    english_learner,
    enrollment,
    enrollment_type,
    expenditure_tuition,
    finance,
    graduation_cohort,
    home_value,
    location,
    measurement,
    measurement_state_target,
    naep,
    naep_state_standard,
    post_graduation,
    private_990,
    private_enrollment,
    private_safety,
    private_school_survey,
    private_tuition,
    property_tax,
    question_two,
    reduced_lunch,
    reference,
    safety,
    special_education_aid,
    spending_notes,
    staff,
    state_class_size,
    state_expenditure,
    state_revenue,
    teacher_education,
    teacher_salary,
    teacher_salary_band,
    town_enrollment,
    village_tax,
)

DATASETS = {
    "acs": acs,
    "adequacy-aid": adequacy_aid,
    "assessment": assessment,
    "census-finance": census_finance,
    "child-care": child_care,
    "class-size": class_size,
    "cost-per-pupil": cost_per_pupil,
    "early-exit": early_exit,
    "education-freedom-account": education_freedom_account,
    "education-freedom-account-provider": education_freedom_account_provider,
    "english-learner": english_learner,
    "enrollment-type": enrollment_type,
    "enrollment": enrollment,
    "finance": finance,
    "doe-form-cost-per-pupil": doe_form_cost_per_pupil,
    "expenditure-tuition": expenditure_tuition,
    "graduation-cohort": graduation_cohort,
    "home-value": home_value,
    "location": location,
    "measurement": measurement,
    "measurement-state-target": measurement_state_target,
    "naep": naep,
    "naep-state-standard": naep_state_standard,
    "post-graduation": post_graduation,
    "private-990": private_990,
    "private-enrollment": private_enrollment,
    "private-safety": private_safety,
    "private-school-survey": private_school_survey,
    "private-tuition": private_tuition,
    "property-tax": property_tax,
    "question-two": question_two,
    "reduced-lunch": reduced_lunch,
    "reference": reference,
    "safety": safety,
    "special-education-aid": special_education_aid,
    "spending-notes": spending_notes,
    "staff": staff,
    "state-class-size": state_class_size,
    "state-expenditure": state_expenditure,
    "state-revenue": state_revenue,
    "teacher-education": teacher_education,
    "teacher-salary": teacher_salary,
    "teacher-salary-band": teacher_salary_band,
    "town-enrollment": town_enrollment,
    "village-tax": village_tax,
}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="python -m app.etl", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    load = commands.add_parser("load", help="load a dataset")
    load.add_argument("dataset", choices=sorted(DATASETS))
    load.add_argument("--year", type=int, action="append", dest="years",
                      help="year to load (repeatable); default: every configured year")
    load.add_argument("--dry-run", action="store_true", help="report the changes, then roll back")
    fetch = commands.add_parser("fetch", help="download a dataset's files from its online service into app/alembic/assets")
    fetch.add_argument("dataset", choices=sorted(name for name, module in DATASETS.items() if hasattr(module, "fetch")))
    args = parser.parse_args(argv)

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    if args.command == "fetch":
        print(f"Saved: {DATASETS[args.dataset].fetch()}")
        return 0
    with engine.connect() as conn:
        transaction = conn.begin()
        try:
            counts = DATASETS[args.dataset].load(conn, args.years)
        except Exception:
            transaction.rollback()
            raise
        if args.dry_run:
            transaction.rollback()
            print(f"Dry run, nothing written: {counts}")
        else:
            transaction.commit()
            print(f"Loaded: {counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
